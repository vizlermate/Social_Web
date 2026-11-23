# Group 24 · One trailer, four languages

Which aspects of the *Minecraft* teaser do viewers discuss across its English, Hindi, Hungarian and Spanish YouTube uploads? We compare the topics people mention, such as casting, visual design and faithfulness to the game.

## Pilot so far

The [collector](youtube_pilot.py) saved public top-level comments posted in the first 14 days after each upload. The [notebook](Group24_pilot.ipynb) selected 30 comments per upload with a fixed random seed. All 120 are ready for human review. Topic results are pending.

| Upload | Comments in the November 23 snapshot |
| --- | ---: |
| English | 129,585 |
| Hindi | 565 |
| Hungarian | 126 |
| Spanish | 5,995 |

These counts group comments by the video they appeared under. Reviewers check the language of each sampled comment. The Spanish upload has English audio with Spanish subtitles, and the Hungarian upload appeared 16 days after the English one. Both differences matter when interpreting the comparison.

## Run the notebook

1. From the repo root, run `uv sync --locked`.
2. Copy the team's `minecraft_pilot.json` snapshot and its matching `language_review_*.json` into `data/` to reproduce the pilot and continue the same annotations. Git ignores these files because they contain comment text.
3. Run `uv run --locked jupyter lab Group24_pilot.ipynb`, open the notebook and select **Run All Cells**. Analysis of the saved files works offline. If the matching review file is missing, the notebook creates a blank sample from the snapshot.

To **collect a fresh snapshot**, enable YouTube Data API v3 and put the key on one line in `api.txt` beside the collector. Run `uv run --locked python youtube_pilot.py`. This replaces `data/minecraft_pilot.json`, so keep a copy of the previous snapshot with its review file. Git ignores `api.txt`.

## Next steps

1. Independently label the same 10 English comments and agree on the topic definitions in the notebook.
2. Each teammate reviews one upload's 30 comments in the current review file. Fill in `actual_language` and `topics`. Multiple topics are allowed. Leave `topics` as `null` until reviewed.
3. Rerun the notebook to generate topic counts and a chart. Each percentage uses the number of topic-labelled comments whose actual language matches that upload.
4. Use the pilot to decide whether to add another matched trailer. For automated analysis, validate the classifier on a fresh human-labelled sample in each language.

**Deliverables:** [LNCS paper](paper_1.png) by 20 December 2026 at 23:59 and [executed notebook with data](code.png) by 21 December at 23:59. The notebook should reproduce the figures and tables used in the paper.
