"""Collect the first 14 days of trailer comments for a Group 24 case study."""
import argparse
import hashlib
import json
import os
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen


ROOT = Path(__file__).resolve().parent
SNAPSHOT = ROOT / "data" / "minecraft_pilot.json"
VIDEOS = {
    "Spanish": "W69tjfH1-tI",
    "Hindi": "2Tvqdl3AsWE",
    "English": "PE2YZhcC4NY",
    "Hungarian": "jKs4IbOQHnI",
}
CASES = {
    "minecraft": (VIDEOS, SNAPSHOT),
    "mario": ({
        "English": "SE1ULjv1_Ck",
        "Spanish": "3BCN5MXdes8",
        "Hindi": "d58gSJsUInM",
        "Hungarian": "z4zTnEyBeXQ",
    }, ROOT / "data" / "mario_14d.json"),
}


class CommentsDisabled(RuntimeError):
    pass


class ProcessingFailure(RuntimeError):
    pass


def api(resource, key, **params):
    url = "https://www.googleapis.com/youtube/v3/" + resource + "?" + urlencode(params)
    try:
        with urlopen(Request(url, headers={"X-Goog-Api-Key": key}), timeout=45) as response:
            return json.load(response)
    except HTTPError as exc:
        detail = json.loads(exc.read()).get("error", {})
        reasons = [item.get("reason", "") for item in detail.get("errors", [])]
        if "processingFailure" in reasons or exc.code in (429, 500, 502, 503, 504):
            raise ProcessingFailure from exc
        if "commentsDisabled" in reasons:
            raise CommentsDisabled from exc
        raise RuntimeError(f"{resource}: HTTP {exc.code} {', '.join(reasons)}") from exc


def timestamp(value):
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def collect_video(language, video, key):
    video_id = video["id"]
    snippet = video["snippet"]
    start = timestamp(snippet["publishedAt"])
    end = start + timedelta(days=14)
    comments = {}
    params = dict(part="snippet", videoId=video_id, order="time", maxResults=100,
                  textFormat="plainText",
                  fields="nextPageToken,items(snippet(topLevelComment(id,snippet(publishedAt,textDisplay))))")
    # The endpoint has no date filter. Follow every page so older launch comments
    # on a popular trailer are reachable. Keep only comments inside the window.
    status = "available"
    while True:
        page = None
        for attempt in range(3):
            try:
                page = api("commentThreads", key, **params)
                break
            except (ProcessingFailure, ConnectionError, TimeoutError, URLError):
                if attempt == 2:
                    status = "incomplete: YouTube pagination failure"
                else:
                    time.sleep(2 ** attempt)
            except CommentsDisabled:
                status = "comments disabled"
                comments.clear()
                break
        if page is None:
            break
        for thread in page["items"]:
            comment = thread["snippet"]["topLevelComment"]
            fields = comment["snippet"]
            if start <= timestamp(fields["publishedAt"]) < end:
                identifier = hashlib.sha256(comment["id"].encode()).hexdigest()
                comments[identifier] = dict(id=identifier, text=fields["textDisplay"],
                                            published_at=fields["publishedAt"])
        token = page.get("nextPageToken")
        if not token:
            break
        params["pageToken"] = token
    print(f"{language}: {status}, {len(comments)} collected in window", flush=True)
    return dict(status=status, language=language, video_id=video_id, title=snippet["title"],
                channel=snippet["channelTitle"], published_at=snippet["publishedAt"],
                duration=video["contentDetails"]["duration"], comments=list(comments.values()))


def collect(key, film="minecraft"):
    uploads, destination = CASES[film]
    metadata = api("videos", key, part="snippet,contentDetails", id=",".join(uploads.values()))
    by_id = {video["id"]: video for video in metadata["items"]}
    if missing := set(uploads.values()) - by_id.keys():
        raise RuntimeError(f"Video metadata unavailable for {sorted(missing)}")
    videos = []
    for language, video_id in uploads.items():
        print(f"Collecting {language}...", flush=True)
        videos.append(collect_video(language, by_id[video_id], key))
    failed = [v["language"] for v in videos if v["status"] != "available"]
    if failed and destination.exists():
        raise RuntimeError(f"Collection incomplete for {', '.join(failed)}. "
                           f"Kept the existing {destination.name}.")
    snapshot = dict(collected_at=datetime.now(timezone.utc).isoformat(), window_days=14,
                    videos=videos)
    destination.parent.mkdir(exist_ok=True)
    with NamedTemporaryFile(mode="w", encoding="utf-8", dir=destination.parent,
                            delete=False, suffix=".tmp") as stream:
        json.dump(snapshot, stream, ensure_ascii=False)
    Path(stream.name).replace(destination)
    print(f"Saved {destination}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--film", choices=CASES, default="minecraft")
    args = parser.parse_args()
    key_file = ROOT / "api.txt"
    key = key_file.read_text(encoding="utf-8-sig").strip() if key_file.is_file() else os.environ.get("YOUTUBE_API_KEY")
    if not key:
        sys.exit("Put the YouTube API key in api.txt next to youtube_pilot.py.")
    collect(key, args.film)
