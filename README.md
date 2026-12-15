# Group 24 · YouTube trailer comments

We compared 138,495 top-level comments from the first 14 days of eight Minecraft and Mario trailer uploads in English, Spanish, Hindi and Hungarian.

## Start here

Open **[Group24_paper.ipynb](Group24_paper.ipynb)** for the paper's three tables, figure and follow-up checks. All three notebooks have saved outputs. You can read them without running any code.

The other two notebooks document earlier work. [Group24_pilot.ipynb](Group24_pilot.ipynb) shows how we selected four Minecraft uploads and prepared an unlabelled review sample. [Group24_analysis.ipynb](Group24_analysis.ipynb) explores recurring words and phrases on those uploads. You can run each notebook independently.

## Reproduce the results

**No YouTube API key is needed for any notebook.** Extract the whole `Group24_code_and_data.zip` before opening the notebooks. The ZIP includes the two saved JSON snapshots in `data/`. These files are private and excluded from Git.

With `uv` installed, run the following in the extracted folder. The first command installs the locked dependencies and may need internet access.

```powershell
uv sync --locked
uv run --locked jupyter lab Group24_paper.ipynb
```

Choose **Run All Cells**. The paper notebook checks both snapshot fingerprints and writes the [counts](results/paper/counts.csv), LaTeX tables and [figure](results/paper/marker-shares.pdf) to `results/paper/`. The other notebooks use the same environment and the Minecraft snapshot.

The [eight-row overview](results/upload_overview.csv) gives counts for each category. The files in `data/readable/` show individual comments and their matches. A blank topic means no rule matched. Rebuild them with `uv run --locked python export_readable.py`. Keep the ZIP and individual comments within the group and assessors.

## Optional collection of new YouTube comments

Only this step uses a YouTube API key. Skip it when reproducing the paper.

1. Create or select a Google Cloud project, enable **YouTube Data API v3**, then choose **APIs & Services → Credentials → Create credentials → API key**. [Google’s setup guide](https://developers.google.com/youtube/registering_an_application)
2. Create a plain-text file named **`api.txt`** in the project root, beside `youtube_pilot.py`. Paste only the key on one line. Git ignores this file. Keep it out of shared ZIPs.
3. Run the command below in a separate project copy. Collection replaces the selected film’s JSON snapshot, and the paper notebook checks the original snapshots by fingerprint. Use `--film mario` for Mario.

```powershell
uv run --locked python youtube_pilot.py --film minecraft
```
