# Job Scraping Module — setup and usage

This document covers **installation** and **how to run** the two standalone scripts in the repository root:

| Script | Purpose |
|--------|---------|
| `test_jobstreet_scraper.py` | Scrapes the ICT job **listing** page(s): titles, companies, URLs, salary, posted time, etc. Writes `jobstreet_jobs.json`. |
| `job_detail_scraper.py` | Visits each job **detail** URL from that JSON and extracts full descriptions, highlights, work type, and related fields. Writes `jobstreet_jobs_detailed.json`. |

Run the listing scraper first, then the detail scraper.

---

## Requirements

- **Python** 3.10+ (3.11 recommended for this repo).
- **Network access** to `https://ph.jobstreet.com`.
- **Chromium** for Playwright (installed via `playwright install` below).

---

## Installation (Windows / PowerShell)

From the project root (`fctc`), where these scripts live:

### 1. Create and activate a virtual environment (recommended)

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

If script execution is blocked:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### 2. Install Python packages

```powershell
pip install playwright beautifulsoup4
```

### 3. Install the Chromium browser for Playwright

```powershell
playwright install chromium
```

This downloads browser binaries used by both scripts (`chromium.launch(headless=True)`).

---

## How to run

Always run commands from the **same directory** as the scripts (so relative paths like `jobstreet_jobs.json` resolve correctly), or adjust `INPUT_FILE` / `OUTPUT_FILE` in the scripts.

### Step 1 — Listing scrape

```powershell
cd c:\Users\joyce\Documents\ml-projects\fctc
python test_jobstreet_scraper.py
```

- **Default URL:** ICT jobs on JobStreet PH (`URL` in the script).
- **Output:** `jobstreet_jobs.json` (`OUTPUT_FILE`).

Optional: enable **multi-page** scraping by editing the `if __name__ == "__main__"` block — uncomment `scrape_multiple_pages(URL, max_pages=3)` and comment out the single-page call. There is a short delay between pages to reduce load on the site.

### Step 2 — Detail scrape

```powershell
python job_detail_scraper.py
```

- **Input:** `jobstreet_jobs.json` (`INPUT_FILE` — must exist from step 1).
- **Output:** `jobstreet_jobs_detailed.json` (`OUTPUT_FILE`).
- **Delay:** `DELAY = 2` seconds between requests (configurable at the top of the file).

---

## Configuration (quick reference)

| Setting | File | Constant | Notes |
|---------|------|----------|--------|
| Listing URL | `test_jobstreet_scraper.py` | `URL` | Category/search URL on `ph.jobstreet.com`. |
| Listing output | `test_jobstreet_scraper.py` | `OUTPUT_FILE` | Default `jobstreet_jobs.json`. |
| Detail input | `job_detail_scraper.py` | `INPUT_FILE` | Must match listing output filename. |
| Detail output | `job_detail_scraper.py` | `OUTPUT_FILE` | Default `jobstreet_jobs_detailed.json`. |
| Pause between detail pages | `job_detail_scraper.py` | `DELAY` | Seconds; increase if you see throttling or errors. |

---

## Behaviour and limitations

- **Headless browser:** Both scripts use Playwright with Chromium in headless mode. You can set `headless=False` in the launch calls for debugging.
- **Site changes:** Selectors rely on JobStreet’s HTML (`data-automation` attributes, `<article>` cards). If the site layout changes, scraping may return empty or partial data until the scripts are updated.
- **Politeness:** Built-in sleeps and delays are there to avoid hammering the server. Respect JobStreet’s terms of use and applicable laws when scraping.
- **Console encoding:** `test_jobstreet_scraper.py` reconfigures stdout to UTF-8 on Windows so characters such as **₱** print correctly.

---

## Troubleshooting

| Issue | What to try |
|-------|-------------|
| `playwright` / browser not found | Run `playwright install chromium` inside the same venv you use to run the scripts. |
| `FileNotFoundError` for `jobstreet_jobs.json` | Run `test_jobstreet_scraper.py` first, or fix `INPUT_FILE` / working directory. |
| No job cards / timeout | JobStreet may have changed the page; try `headless=False`, increase timeouts, or update selectors. |
| Empty or partial details | Check network and whether `data-automation="jobAdDetails"` still exists on job pages. |

---

## Dependencies (summary)

```
playwright
beautifulsoup4
```

No other packages are required for these two scripts.
