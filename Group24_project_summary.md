# Group 24 · Two films, four languages, eight conversations

*The Social Web · Project notes for the video presentation and notebook submission*

## The project in one minute

We started with a question about the Minecraft teaser. If you opened the comments under a different language version, would you get the same impression of what people were discussing? We then repeated the comparison with the second Super Mario Bros. trailer to see which patterns carried over.

We collected **138,495 accessible top-level YouTube comments** from the first 14 days of eight uploads. One video, English Minecraft, supplied **93.6%** of them. To give each conversation a chance to show its own pattern, we calculated percentages separately for every upload.

We looked for words and phrases about visuals, casting, faithfulness to the game, and voices or localisation. **Visual design led on English, Spanish and Hindi Minecraft. Voice and localisation led on Hungarian Minecraft and all four Mario uploads.** Adding Mario changed how we understood the Hungarian result. What looked distinctive in one campaign occurred across all four uploads in the other.

The words behind a result matter, too. On English Mario, 270 comments matched the voice category, but only 10 of those explicitly mentioned dubbing or subtitles. We can say what wording appeared. Whether people approved of the voices remains an open question.

**For a quick walkthrough**, open [Group24_paper.ipynb](Group24_paper.ipynb). The three tables and the figure are saved alongside the code that produced them. All three notebooks can run independently from the extracted submission ZIP without a YouTube API key.

**In these notes** · [Study design](#what-we-compared) · [Project history](#how-the-project-developed) · [Collection](#how-we-collected-the-comments) · [Counting rules](#how-one-comment-becomes-a-count) · [Results](#what-we-found) · [Checks](#what-changed-when-we-tested-our-choices) · [Video guide](#presenting-the-project) · [Saved outputs](#what-we-included-in-the-submission) · [Reproduction](#how-to-reproduce-the-results)

## What we compared

**Across four language-targeted YouTube uploads of each of two game-to-film trailers, which aspects of adaptation do early comments mention most often, and which patterns recur across films?**

A trailer gives people something specific to discuss before a film opens. A player might recognise a creature by its shape or a character by its voice. The same campaign can reach people through several channels, each with its own comment section. We chose two game adaptations with corresponding uploads in four languages our team could cover.

We made two comparisons. Within a film, we asked whether the same category led across uploads. Then we paired the two films by upload target, for example English Minecraft with English Mario. The people commenting on the two videos could be entirely different.

| Film and trailer | Upload target | YouTube channel | Published in UTC | Comments |
|---|---|---|---|---:|
| A Minecraft Movie · teaser | English | Warner Bros. | 4 Sep 2024 | 129,585 |
| Minecraft | Spanish | Warner Bros. Pictures Latinoamérica | 4 Sep 2024 | 5,995 |
| Minecraft | Hindi | Warner Bros. India | 4 Sep 2024 | 565 |
| Minecraft | Hungarian | IGN Hungary | 20 Sep 2024 | 126 |
| The Super Mario Bros. Movie · trailer 2 | English | IGN | 29 Nov 2022 | 2,028 |
| Mario | Spanish | KinoCheck Español | 29 Nov 2022 | 117 |
| Mario | Hindi | Universal Pictures India | 29 Nov 2022 | 53 |
| Mario | Hungarian | IGN Hungary | 29 Nov 2022 | 26 |

**An upload label describes the video.** A Spanish sentence under the English upload belongs to that upload's conversation. We have no information about the writer's nationality, residence or first language.

The footage corresponded within each campaign, but the viewing conditions differed. The first Spanish Minecraft candidate had comments disabled. Its replacement had English speech with Spanish subtitles. The Hungarian dub went live 16 calendar days after the other three uploads, after all three observation windows had closed. The four Mario uploads went live within 34 minutes of each other. Video lengths ranged from 78 to 89 seconds for Minecraft and 129 to 146 seconds for Mario.

## How the project developed

We started by checking which uploads we could compare, explored the Minecraft comments, then repeated the comparison for Mario. We kept each stage in a separate notebook so readers can see which decisions carried over into the paper.

### 1. Could we compare four Minecraft uploads?

[Group24_pilot.ipynb](Group24_pilot.ipynb) checked availability, publication times, durations and counts. We also built a way to review language and topics by hand. A random sample from all Minecraft comments would have given us almost entirely English-upload comments. To give each upload equal space in the review, we sorted by hashed comment ID and used seed 24 to draw 30 comments per upload, 120 in total. The notebook keeps a separate review file for each snapshot so rerunning it preserves existing work.

The pilot allowed several specific topics per comment, plus standalone labels for general reactions and other material. The proposed human comparison would have used reviewed comments whose language matched the upload. **All 120 entries were unlabelled.** The zeros in the saved output refer to completed labels. Plotting zero mention rates would imply that reviewers had read the sample and found no mentions, so the final cell explains why there is no manual topic chart. We cannot estimate dictionary accuracy from this sample.

### 2. What could we learn from Minecraft alone?

[Group24_analysis.ipynb](Group24_analysis.ipynb) measured the four categories and explored recurring expressions outside our lists. [discovery.py](discovery.py) sampled up to 3,000 distinct, nonempty normalised texts per upload with seed 24. It removed common words, then represented each text by the words and adjacent word pairs that distinguished it from others (TF-IDF).

We fitted four groups of terms per upload using non-negative matrix factorisation (NMF). The [exploratory results](results/exploratory_themes.csv) include groups around *Jack Black* and *story mode* on English Minecraft and *pink sheep* on Hindi Minecraft. A recurring name can be informative even when it tells us little about whether someone discussed the actor's casting.

We fitted the model twice, with random seeds 24 and 42, then paired groups across the two runs to maximise their total cosine similarity. A score near 1 means the two groups give similar weight to the same words. One Hungarian pair scored just 0.001, showing how much the result could change when the model started differently. The groups also came from separate fits, so “group 1” could mean something different on every upload. For comparisons across films, we needed categories with the same definition even in a section of 26 comments.

### 3. Would the Minecraft pattern recur on Mario?

We added four Mario uploads and kept the Minecraft dictionary and time window. A word like *voice* had to count the same way on a video with 26 comments as on one with 129,585. Fitting a new topic model to each section would have made it hard to tell whether the leading topic changed or the model simply grouped the words differently.

[Group24_paper.ipynb](Group24_paper.ipynb) reads both snapshots and calls [analysis.py](analysis.py) to count matches across the full comment sections. The notebook generates the displayed tables and their LaTeX versions from the same rows. It also reports the film totals, the English Minecraft share of the full dataset, and the leading category under each filter. Neither the exploratory groups nor the pilot labels determine those rankings.

## How we collected the comments

We retrieved Minecraft on **23 November 2026** (136,271 comments) and Mario on **28 November 2026** (2,224 comments). These are retrieval dates. The comments themselves came from the trailers' launch periods in 2024 and 2022. A comment deleted or hidden before retrieval could no longer appear in our data.

The [collector](youtube_pilot.py) uses the YouTube Data API v3. We chose top-level comments because each starts a new thread under the video. A reply can be a reaction to another commenter, so we left replies out. We gave each comment equal weight regardless of likes or views.

1. **Identify the videos.** `CASES` holds the eight video IDs. `collect()` retrieves the metadata with `videos.list` and checks that every requested video is present.
2. **Read the threads.** `collect_video()` requests up to 100 threads per page in time order through `commentThreads.list`. It follows each `nextPageToken` to reach older comments, taking only the top-level comment from each thread.
3. **Apply the time window.** Keep a comment if `upload time ≤ comment time < upload time + 14 days`, using UTC. For example, English Minecraft opened on 4 September at 13:00:32 UTC. A comment at exactly 13:00:32 UTC on 18 September falls outside the window. This gives each upload the same amount of time to attract early responses.
4. **Keep one record per comment ID.** Each entry contains the text, publication timestamp and a SHA-256 hash of the comment ID. Seeing the same ID twice leaves one record. Identical words posted under two different comment IDs still count twice, even if the same person wrote both.
5. **Save a snapshot.** The collector tries a page up to three times for temporary failures and flags disabled or incomplete uploads. It protects an existing snapshot if a collection is incomplete. A successful run writes a temporary file and then replaces the destination.

The paper notebook checks a second kind of hash, a fingerprint of each **whole JSON file**. This tells us whether we have the exact study inputs. `measure()` also checks upload availability, one entry per target language, timestamps within the window and unique IDs within each upload. All eight uploads passed.

## How one comment becomes a count

First, `normalise()` in [analysis.py](analysis.py) decodes HTML entities, standardises Unicode using NFKC, folds uppercase and lowercase together, removes URLs and collapses whitespace. This prevents a word in a link from creating a match and makes text comparisons more consistent.

Next, `measure()` searches the text using the same four multilingual sets of regular expressions on every upload. The expressions use word boundaries and selected word endings. We included Devanagari and some Romanised Hindi forms. A comment can mix languages without going through translation or a language filter first.

| Category | What we looked for | Examples from the rules |
|---|---|---|
| Visual design | Appearance, animation, effects or production style | `CGI`, `live action`, `animación`, `látvány` |
| Casting and acting | Choice of actors or their performances | `actor`, `reparto`, `színész`, `abhinay` |
| Game fidelity | An explicit comparison with the game or source | `true to the game`, `como en el juego`, `game jaisa` |
| Voice and localisation | Voices, dubbing or subtitles | `voice`, `voz`, `szinkron`, `आवाज़`, `awaaz` |

**Mention rate (%) = 100 × comments matching the category ÷ all eligible comments on that upload.**

Here is a miniature example using invented text. Each row represents one comment on the same upload.

| Example | What the code counts | Why |
|---|---|---|
| “The CGI is great, but the CGI can't save the acting.” | Visual + casting | Repeating CGI still gives one visual match. The word “acting” triggers a second category. |
| “I liked the voice acting.” | Voice + casting | The word `acting` also satisfies the casting rule. |
| “Jack Black!” | No category | The name alone gives no explicit casting term. |
| “The dub sounds good.” | Voice | It also qualifies for the narrower dubbing check. |

Three of the four comments match something, so coverage is **75%**. Casting and voice each match two of four (50%), visual design matches one (25%) and fidelity matches none. Adding category counts gives five hits across just three matched comments. The `Any marker` count handles this overlap by counting each matched comment once. The unmatched name still counts towards the four comments in the denominator.

The same rules would count praise and criticism of CGI equally. They can miss an indirect reference, like describing a character's appearance without using a listed term. They can also count an ambiguous word in the wrong context. We measured explicit mentions and did no sentiment scoring.

## What we found

The [paper figure](results/paper/marker-shares.pdf) shows only the leading category on each upload. The table below includes all four, with **the leader in bold**. Percentages use the total in the same row. “Any” is the share of comments matching at least one rule.

| Upload | Total | Visual | Casting | Fidelity | Voice | Any |
|---|---:|---:|---:|---:|---:|---:|
| Minecraft English | 129,585 | **10,483 (8.1%)** | 2,427 (1.9%) | 240 (0.2%) | 390 (0.3%) | 12,350 (9.5%) |
| Minecraft Spanish | 5,995 | **443 (7.4%)** | 106 (1.8%) | 22 (0.4%) | 22 (0.4%) | 547 (9.1%) |
| Minecraft Hindi | 565 | **34 (6.0%)** | 6 (1.1%) | 0 | 11 (1.9%) | 49 (8.7%) |
| Minecraft Hungarian | 126 | 4 (3.2%) | 0 | 1 (0.8%) | **13 (10.3%)** | 18 (14.3%) |
| Mario English | 2,028 | 24 (1.2%) | 111 (5.5%) | 4 (0.2%) | **270 (13.3%)** | 321 (15.8%) |
| Mario Spanish | 117 | 7 (6.0%) | 1 (0.9%) | 0 | **12 (10.3%)** | 18 (15.4%) |
| Mario Hindi | 53 | 1 (1.9%) | 0 | 0 | **13 (24.5%)** | 14 (26.4%) |
| Mario Hungarian | 26 | 0 | 0 | 0 | **2 (7.7%)** | 2 (7.7%) |

**Why keep the uploads separate?** As an illustration, add up the visual and voice columns in the [counts](results/paper/counts.csv). Visual design would win by 10,996 to 733 if we pooled the comments. Yet voice leads on **five of eight uploads**. Both observations are true. The first gives the biggest comment section the most influence. The second answers our question about how often a pattern recurs.

- **The leader changed in three of four pairs.** English, Spanish and Hindi switched from visual design on Minecraft to voice on Mario. Hungarian was the only pair where voice led twice. The Mario side of that comparison rests on just two matches. A single comment out of 26 represents 3.8 percentage points.
- **Counts and rates tell different stories.** English Mario had 270 voice matches, far more than Hindi Mario's 13. Yet the Hindi upload had the higher rate because those 13 came from only 53 comments.
- **Most comments fell outside the dictionary.** Coverage ranged from 7.7% to 26.4%. On English Minecraft, 117,235 comments matched none of the rules. Even the leading category there appeared explicitly in just 8.1% of comments. We cannot conclude that visuals dominated the entire conversation or that a zero for fidelity means nobody compared the film with the game.

## What changed when we tested our choices

### How often did voice matches explicitly name dubbing or subtitles?

The last code cell in [the paper notebook](Group24_paper.ipynb) searches for a narrower set of terms, including `dubbed`, `subtitles`, `doblaje`, `szinkron` and `डबिंग`. The code checks that every narrow match also qualifies for the broad voice category. **The denominator now includes only comments that matched voice and localisation.**

| Upload target | Minecraft · explicit dub or subtitle terms / voice matches | Mario · explicit dub or subtitle terms / voice matches |
|---|---:|---:|
| English | 13 / 390 (3.3%) | 10 / 270 (3.7%) |
| Spanish | 11 / 22 (50.0%) | 2 / 12 (16.7%) |
| Hindi | 10 / 11 (90.9%) | 13 / 13 (100%) |
| Hungarian | 13 / 13 (100%) | 2 / 2 (100%) |

For the video, start with **2,028 English Mario comments**. Of these, 270 mention voice or localisation (13.3%). Of those 270, only 10 explicitly name dubbing or subtitles (3.7%). The other 260 could include discussion of a character's voice or performance. The wording alone cannot establish what each writer meant. On Hindi Mario, all 13 voice matches contained a narrower term.

### Did repeated wording or the language filter change the result?

We ran each check on the full upload independently. The columns below show how many observations remained under each rule. We never passed the deduplicated texts into the language filter.

| Upload | All comments | Distinct nonempty texts | Target score ≥ 0.70 | Target score ≥ 0.90 |
|---|---:|---:|---:|---:|
| Minecraft English | 129,585 | 116,711 | 97,164 | 77,069 |
| Minecraft Spanish | 5,995 | 5,719 | 4,245 | 3,030 |
| Minecraft Hindi | 565 | 560 | 6 | 5 |
| Minecraft Hungarian | 126 | 126 | 104 | 89 |
| Mario English | 2,028 | 2,005 | 1,602 | 1,191 |
| Mario Spanish | 117 | 116 | 77 | 57 |
| Mario Hindi | 53 | 52 | 0 | 0 |
| Mario Hungarian | 26 | 26 | 25 | 19 |

**Keeping the first occurrence of each distinct, nonempty normalised text per upload preserved all eight leaders.** English Minecraft went from 10,483 visual matches in 129,585 comments to 10,298 in 116,711 distinct texts. The rate changed from 8.1% to 8.8%, even though the ranking stayed the same. This check addresses copied wording. It cannot identify repeat authors or bots.

**To test the language filter**, we required at least five alphabetic characters after normalisation. The fastText lite model in `fast-langdetect` then had to rank the upload's target language first. We compared a more permissive cutoff (0.70) with a stricter one (0.90) to see how quickly the sample shrank and whether the leader changed. A score of 0.90 does not mean we measured 90% accuracy. We have no human accuracy estimate for these comments.

Both thresholds preserved the six English, Spanish and Hungarian leaders. On Hindi Minecraft, six comments survived at 0.70 and five at 0.90. Each subset contained one voice match and no visual matches. On Hindi Mario, both subsets were empty. **An empty subset has no mention rate.** We cannot conclude that nobody wrote in Hindi.

### Where did the Hindi-targeted comments go?

For these notes we reran the filter and counted the first reason each comment failed at 0.70. This extra breakdown explains the totals on slide 8. The paper reports the retained counts.

| Outcome at 0.70 | Minecraft Hindi | Mario Hindi |
|---|---:|---:|
| Fewer than five letters, so the model did not run | 51 | 7 |
| Another language ranked first | 505 | 46 |
| Hindi ranked first but scored below 0.70 | 3 | 0 |
| Hindi ranked first and met the threshold | 6 | 0 |
| **Total** | **565** | **53** |

Most exclusions occurred because another language ranked first. Some comments may genuinely use other languages. Others may mix Hindi and English or write Hindi in Latin characters. Without bilingual review, we cannot separate those possibilities. This is why the main analysis keeps the whole conversation under each upload.

## What the evidence supports

We can describe differences between these eight comment sections. Each film and target language combination has just one upload. A large number of comments on that upload gives us no additional independent channels to compare. Release timing, publisher, promotion, soundtrack and film all vary. We therefore reported descriptive differences without significance tests or claims that language caused the differences.

We also observe only those people who chose to post a top-level comment that was still accessible when we collected it. We cannot use the results to estimate the preferences of everyone who watched either trailer.

**What would we improve first?** We would ask bilingual readers to label a sample of both matched and unmatched comments from every upload independently, recording language mixing separately. We could then measure agreement between readers, the fraction of dictionary hits that are genuine (precision), and the fraction of genuine mentions we capture (recall). A follow-up study could include more channels and films, document audio and subtitles, and collect at fixed intervals from launch.

## Presenting the project

This is one way to divide the existing ten slides into four speaking parts. The examples below use aggregate results and can be shown without displaying individual comments.

| Slides | Question to answer | What to show or say |
|---|---|---|
| 1–2 | Why compare separate uploads? | Start with the teaser question. Point out that 129,585 comments came from one upload and just 8,910 from the other seven combined. |
| 3–5 | How did we count a mention? | Explain the 14-day window and the Spanish and Hungarian cases. Use the notebook's CGI and acting example to demonstrate two categories and one comment. |
| 6–7 | What did adding Mario change? | Read across the three pairs that switched. Flag the two Hungarian Mario matches. Then walk through 2,028 → 270 → 10 to explain the change of denominator. |
| 8–10 | How much can we conclude? | Show 565 → 6 and 53 → 0. Explain why we kept mixed-language discussion. Close with the limits of one upload per case and the need for bilingual validation. |

**For a short screen share**, open the saved paper notebook. Start with the output under Table 1 showing that one upload supplied 93.6% of the comments. Read the English pair in Figure 1, then scroll to the last **code** cell for the 10/270 result. The closing Markdown cell explains what adding Mario changed. You can show the entire sequence without running code or opening a raw comment file.

**Keep individual comments out of the recording.** We omitted usernames, author IDs and profile links, but someone could still search for a distinctive sentence and identify its author. Keep the raw JSON, review files, individual comment CSVs and private ZIP within the team and assessors. Keep the API key off screen. Use the aggregate chart and invented examples for the video.

## What we included in the submission

The private **`Group24_code_and_data.zip`** contains the three executed notebooks, both JSON snapshots, the Python scripts, the [README](README.md), the locked environment files and the exported results. The older `Group24_notebook_and_data.zip` covers Minecraft alone. The table below shows what a reader can inspect before running anything.

| Notebook | Saved outputs | What to look for |
|---|---|---|
| [Group24_paper.ipynb](Group24_paper.ipynb) | Three tables, Figure 1, sample totals, rankings and dubbing counts | Start here for the two-film comparison. The final code cell changes the denominator from all comments to voice matches. |
| [Group24_analysis.ipynb](Group24_analysis.ipynb) | Three tables and two plots | Compare the Minecraft mention rates and the share of comments retained by each filter. The last table shows how stable the exploratory word groups were across runs. |
| [Group24_pilot.ipynb](Group24_pilot.ipynb) | Four video links, collection details, review counts and a message explaining the missing manual plot | Follow how we selected the uploads and prepared the 120-comment review sample. |

Each notebook has five code cells with saved outputs. The Markdown around them explains the choices behind the code, including the Spanish replacement, the two-week window, the fixed dictionary and the two language cutoffs. The [README](README.md) separates the steps for reproducing the paper from the optional steps for collecting new data.

## How to reproduce the results

**For a quick check with only the repository**, open [results/paper/counts.csv](results/paper/counts.csv). It has 192 rows, covering eight uploads × four ways of selecting comments × six measures (total, any match and four categories). Filter for `Mario`, `English` and `All comments` to find the total of 2,028 and the voice count of 270. The narrower count of 10 appears in the notebook's last output.

**For a full rerun**, extract the entire `Group24_code_and_data.zip` so the notebooks can find the scripts and the two snapshots, `data/minecraft_pilot.json` and `data/mario_14d.json`. Git excludes those snapshots because they contain individual comments. From the extracted folder, run these commands in PowerShell with `uv` installed. The first command may need internet access to install the locked dependencies.

```powershell
uv sync --locked
uv run --locked jupyter lab Group24_paper.ipynb
```

Choose **Run All Cells**. The paper notebook reads both snapshots directly. To run either earlier notebook, open it in the same JupyterLab session. Each reads the Minecraft snapshot independently. There is no required execution order.

**Only fresh YouTube collection needs an API key.** The ZIP excludes the key. Even the pilot can list the videos without contacting YouTube because it imports the saved video IDs. Running the collector again could replace the study files and cause the paper's fingerprint check to fail, so use a separate copy for any new collection.

| Where to look | What it contains |
|---|---|
| [uploads.tex](results/paper/uploads.tex) | Paper Table 1 with channels, dates and sample sizes |
| [markers.tex](results/paper/markers.tex) and [marker-shares.pdf](results/paper/marker-shares.pdf) | Table 2 with all categories and Figure 1 with each upload's leader |
| [subsets.tex](results/paper/subsets.tex) | Table 3 with all four denominators per upload |
| [export_readable.py](export_readable.py) | Rebuilds the aggregate overview and eight private chronological CSVs with timestamps, text and matched categories |
| [analysis_data/](analysis_data/) and [results/topic_rates.csv](results/topic_rates.csv) | Earlier Minecraft-only aggregates. The exploratory notebook can recreate its tables and plots from these saved aggregates without raw comments. |

### How we checked the submission

On 15 December 2026, we cleared the saved outputs in temporary copies and ran each notebook in a separate Jupyter kernel, with no API key or previous results folder. All **15 code cells** ran and produced outputs. The pilot recreated the same 120-row sample. The regenerated counts, LaTeX tables, exploratory CSVs, overview and eight private comment exports matched the saved files byte for byte. The three figures matched when rendered.

We then extracted the rebuilt ZIP into a fresh environment and reran the paper notebook without the results folder. The run took about 34 seconds on the test machine. All 192 rows of counts, the three paper tables and the rendered figure matched the originals. The text, tables and chart displayed in the notebook also matched the saved outputs. This confirms that someone else can reproduce the calculations from the supplied data. Assessing how accurately the rules capture what people meant still requires human review.
