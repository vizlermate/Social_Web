# Social Web · Group 24

The pilot compares comments on four language versions of the Minecraft teaser during the first 14 days after each upload.

From this repository, install the locked environment and open the notebook:

```powershell
uv sync --locked
uv run --locked jupyter lab Group24_pilot.ipynb
```

To collect the pilot data, enable YouTube Data API v3 for your Google Cloud project and enter its API key in a PowerShell terminal:

```powershell
$env:YOUTUBE_API_KEY = [System.Net.NetworkCredential]::new('', (Read-Host 'YouTube API key' -AsSecureString)).Password
uv run --locked python youtube_pilot.py
```

Run all notebook cells after collection. Compare the four upload dates, verify the footage, and inspect the eligible comment counts. The notebook creates a language-review JSON file under `data/` containing up to 30 comments per upload. Have each reviewer fill in `actual_language`, then rerun the last cell for language counts. Record mixed-language and unclear comments explicitly.

Git ignores the local snapshot and annotations. For reproducibility, keep the snapshot used for analysis together with the corresponding review file. Rerunning the collector replaces the current snapshot.
