# Group 24 · YouTube trailer comments

We compared 138,495 top-level comments from the first 14 days of eight Minecraft and Mario trailer uploads in English, Spanish, Hindi and Hungarian.

## Explore the data

- **Compare uploads.** Open the [eight-row overview](results/upload_overview.csv). Each topic column counts comments that mention it. A comment can match several topics. The [paper figure](results/paper/marker-shares.pdf) shows which topic leads on each upload.
- **Read comments.** Extract the private coursework ZIP (`dist/Group24_code_and_data.zip`) and open a file in `data/readable/`, such as `mario_spanish.csv`. Each row shows the time, comment and matched topics. A blank topic means the dictionary found no match. Keep individual comments within the course group and assessors.

## Reproduce the paper

From the extracted ZIP folder, run:

```powershell
uv sync --locked
uv run --locked jupyter lab Group24_paper.ipynb
```

Choose **Run All Cells**. The notebook reads the two saved JSON snapshots in `data/` and writes the tables and figure to `results/paper/`. No API key is needed for this step. To rebuild the readable CSVs, run `uv run --locked python export_readable.py`.

## Collect new YouTube comments

1. Create or select a Google Cloud project, enable **YouTube Data API v3**, then choose **APIs & Services → Credentials → Create credentials → API key**. [Google’s setup guide](https://developers.google.com/youtube/registering_an_application)
2. Create a plain-text file named **`api.txt`** in the project root, beside `youtube_pilot.py`. Paste only the key on one line. Git ignores this file. Keep it out of shared ZIPs.
3. Run the command below in a separate project copy. Collection replaces the selected film’s JSON snapshot, and the paper notebook checks the original snapshots by fingerprint. Use `--film mario` for Mario.

```powershell
uv run --locked python youtube_pilot.py --film minecraft
```
