"""Offline measurements for the Minecraft and Mario trailer case studies."""
import csv
import hashlib
import html
import json
import re
import unicodedata
import warnings
from collections import Counter
from datetime import datetime, timedelta
from pathlib import Path

# The bundled lite model never uses the downloader's optional Jupyter progress bar.
with warnings.catch_warnings():
    warnings.filterwarnings("ignore", message=r"IProgress not found\.", module=r"tqdm\.auto$")
    from fast_langdetect import detect

CODES = {"English": "en", "Spanish": "es", "Hindi": "hi", "Hungarian": "hu"}
# Four dictionaries are searched together on every upload. Romanised Hindi and
# English loanwords are common. Names alone do not establish a discussion topic.
TERMS = {
    "Visual design": [
        r"visuals?|graphics?|animations?|animated|cgi|live[ -]action|character design|art style|textures?",
        r"visuales?|gr[aá]fic[oa]s?|animaci[oó]n|animad[oa]s?|dise[ñn]o|texturas?",
        r"animáció\w*|animált\w*|grafik[áa]\w*|látvány\w*|élőszereplős\w*",
        r"एनिमेशन|एनीमेशन|ग्राफिक्स|ग्राफ़िक्स|डिज़ाइन|डिजाइन|विजुअल",
    ],
    "Casting and acting": [
        r"casting|cast|recast|actors?|actress(?:es)?|acting|performances?",
        r"actores|actri(?:z|ces)|actuaci[oó]n|reparto|elenco",
        r"színész\w*|szereposztás\w*|alakítás\w*",
        r"एक्टिंग|एक्टर|अभिनेता|अभिनय|कलाकार|अदाकारी|kalakaar|abhinay",
    ],
    "Game fidelity": [
        r"faithful|unfaithful|source material|true to the game|(?:like|unlike) the game|accurate to the game",
        r"fiel(?:es)? al (?:video)?juego|como (?:en )?el (?:video)?juego|material original",
        r"játékhoz hű|hű a játékhoz|mint a játékban|játékhű\w*",
        r"गेम जैस[ाी]|खेल जैस[ाी]|game jais[ai]|game ke jaisa",
    ],
    "Voice and localisation": [
        r"voices?|voiceover|dub(?:s|bed|bing)?|subtitles?|subbed|voice acting",
        r"vo[zc](?:es)?|doblaje|doblad[oa]s?|subt[ií]tulos?|subtitulad[oa]s?",
        r"szinkron\w*|felirat\w*|hangja\w*",
        r"आवा[ज़ज]+|डबिंग|डब|सबटाइटल|awaaz|aawaz|dubbing",
    ],
}
PATTERNS = {topic: re.compile(r"(?<!\w)(?:" + "|".join(parts) + r")(?!\w)")
            for topic, parts in TERMS.items()}
SCOPES = ("All comments", "Unique texts", "Target language (0.70)", "Target language (0.90)")
URL = re.compile(r"https?://\S+|www\.\S+")


def normalise(raw):
    text = unicodedata.normalize("NFKC", html.unescape(raw)).casefold()
    return " ".join(URL.sub(" ", text).split())


def measure(snapshot):
    """Aggregate counts without exporting text or user identifiers."""
    rows = []
    seen_uploads = set()
    for video in snapshot["videos"]:
        upload = video["language"]
        if upload in seen_uploads or video["status"] != "available":
            raise ValueError(f"Duplicate or incomplete upload: {upload}")
        seen_uploads.add(upload)
        start = datetime.fromisoformat(video["published_at"])
        seen_ids, seen_text = set(), set()
        counts = Counter()
        for comment in video["comments"]:
            time = datetime.fromisoformat(comment["published_at"])
            if not start <= time < start + timedelta(days=snapshot["window_days"]):
                raise ValueError("Comment outside observation window")
            if comment["id"] in seen_ids:
                raise ValueError("Duplicate ID within upload")
            seen_ids.add(comment["id"])
            text = normalise(comment["text"])
            hits = tuple(name for name, pattern in PATTERNS.items() if pattern.search(text))
            scopes = ["All comments"]
            if text and text not in seen_text:
                scopes.append("Unique texts")
                seen_text.add(text)
            if sum(c.isalpha() for c in text) >= 5:
                prediction = detect(text, model="lite")[0]
                if prediction["lang"] == CODES[upload]:
                    for threshold, scope in zip((0.7, 0.9), SCOPES[2:]):
                        if prediction["score"] >= threshold:
                            scopes.append(scope)
            for scope in scopes:
                counts[scope, "Total"] += 1
                counts[scope, "Any marker"] += bool(hits)
                counts.update((scope, hit) for hit in hits)
        for scope in SCOPES:
            for metric in ("Total", "Any marker", *TERMS):
                rows.append(dict(upload=upload, video_id=video["video_id"], scope=scope,
                                 metric=metric, count=counts[scope, metric]))
    if seen_uploads != CODES.keys():
        raise ValueError("Expected one upload per study language")
    return rows


def export_counts(source, destination):
    raw = source.read_bytes()
    snapshot = json.loads(raw)
    rows = measure(snapshot)
    destination.mkdir(exist_ok=True, parents=True)
    with (destination / "counts.csv").open("w", newline="", encoding="utf8") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    metadata = dict(snapshot_sha256=hashlib.sha256(raw).hexdigest(),
                    collected_at=snapshot["collected_at"], window_days=snapshot["window_days"],
                    uploads=[{k:v for k,v in video.items() if k != "comments"}
                             for video in snapshot["videos"]])
    (destination / "source.json").write_text(json.dumps(metadata, indent=2, ensure_ascii=False), encoding="utf8")
    return rows
