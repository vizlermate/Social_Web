"""Export a per-upload overview and chronological comment CSVs from local snapshots."""
import csv
import json
from collections import Counter

from analysis import CODES, PATTERNS, normalise
from youtube_pilot import CASES, ROOT


def spreadsheet_text(text):
    # Preserve user text as a literal when a spreadsheet opens the CSV.
    if text.lstrip().startswith(("=", "+", "-", "@")) or text.startswith(("\t", "\r", "\n")):
        return "'" + text
    return text


def main():
    sources = {}
    for film, (_, path) in CASES.items():
        if not path.is_file():
            raise SystemExit(f"Missing {path.name}. Extract both study snapshots into data/ first.")
        snapshot = json.loads(path.read_bytes())
        uploads = {video["language"]: video for video in snapshot["videos"]}
        if (snapshot["window_days"] != 14 or len(snapshot["videos"]) != len(CODES)
                or uploads.keys() != CODES.keys()
                or any(video["status"] != "available" for video in uploads.values())):
            raise ValueError(f"Expected four complete 14-day uploads in {path.name}")
        sources[film] = uploads

    comments_dir = ROOT / "data" / "readable"
    comments_dir.mkdir(parents=True, exist_ok=True)
    overview = []
    for film, uploads in sources.items():
        for language in CODES:
            comments = sorted(uploads[language]["comments"], key=lambda c: c["published_at"])
            counts = Counter()
            filename = comments_dir / f"{film}_{language.lower()}.csv"
            with filename.open("w", newline="", encoding="utf-8-sig") as stream:
                writer = csv.writer(stream)
                writer.writerow(["Published (UTC)", "Comment", "Matched topics"])
                for comment in comments:
                    text = normalise(comment["text"])
                    hits = [topic for topic, rule in PATTERNS.items() if rule.search(text)]
                    counts.update(hits)
                    writer.writerow([comment["published_at"], spreadsheet_text(comment["text"]),
                                     ", ".join(hits)])
            overview.append([film.title(), language, len(comments), *[counts[t] for t in PATTERNS]])

    destination = ROOT / "results" / "upload_overview.csv"
    destination.parent.mkdir(parents=True, exist_ok=True)
    with destination.open("w", newline="", encoding="utf-8-sig") as stream:
        writer = csv.writer(stream)
        writer.writerow(["Film", "Upload language", "Total comments", *PATTERNS])
        writer.writerows(overview)
    print(f"Wrote {destination} and {len(overview)} comment files in {comments_dir}")


if __name__ == "__main__":
    main()
