# Group 24 · Game-to-film trailers on YouTube

The [paper notebook](Group24_paper.ipynb) compares the first 14 days of eight Minecraft and Mario uploads. It reproduces the three paper tables, the figure, and the voice and localisation follow-up. Extract the private coursework package in `dist/Group24_code_and_data.zip`, run `uv sync --locked` there, then `uv run --locked jupyter lab Group24_paper.ipynb` and choose **Run All Cells**. The two snapshots are included in that ZIP. Results are saved to `results/paper/`.

## Earlier Minecraft analysis

[Group24_analysis.ipynb](Group24_analysis.ipynb) is the automated analysis for the Minecraft teaser case study. It compares 136,271 public top-level comments across English, Spanish, Hindi and Hungarian uploads during the first 14 days after each upload. The November 23 snapshot is fixed. The original [pilot notebook](Group24_pilot.ipynb) remains available for optional manual annotation.

## Reproduce the results

From this directory, run:

```powershell
uv sync --locked
uv run --locked jupyter lab Group24_analysis.ipynb
```

Choose **Run All Cells**. With the original snapshot at `data/minecraft_pilot.json`, the notebook recomputes the measurements offline. With only the files in `analysis_data/`, it recreates all tables and figures from their aggregate inputs. The saved notebook includes the results. The local coursework ZIP in `dist/` includes the private original snapshot for full reproduction; keep its circulation within the authorised course audience.

## What the analysis measures

- [analysis.py](analysis.py) checks ID uniqueness and the observation window. It counts explicit markers for visual design, casting/acting, game fidelity and voice/localisation. It repeats the comparison on unique texts and on comments assigned to the upload language at two fastText score thresholds.
- [discovery.py](discovery.py) finds recurring terms independently for each upload using TF-IDF and nonnegative matrix factorisation. It compares two initialisations and exports component terms, sample sizes and stability.
- [results/](results/) contains topic counts and rates, language-filter retention, exploratory themes and two PDF figures for the paper. Every percentage has a denominator. Topics can overlap.

Visual-design markers lead among the four categories on the English, Spanish and Hindi uploads. Voice/localisation markers lead on the Hungarian upload (13 of 126 comments). Only six Hindi-upload comments meet the 0.70 Hindi-language filter. These findings describe particular comment sections and word choices. The dictionaries and detector have no human accuracy assessment here.

## Data and scope

The Spanish teaser has English audio and Spanish subtitles. IGN Hungary posted the Hungarian dub 16 days later. Upload, channel, timing and language differ together. This study does not establish audience nationality, causal effects, attitudes or general patterns across films.

[youtube_pilot.py](youtube_pilot.py) collects the data. For a new collection, store a YouTube Data API v3 key in the ignored `api.txt` file and run `uv run --locked python youtube_pilot.py`. This replaces the local snapshot. Preserve the study copy and its fingerprint before collecting again. No API key is needed for the saved analysis.

**Course deadlines:** [Paper](paper_1.png), 20 December 2026 at 23:59. [Notebook and data](code.png), 21 December at 23:59.
