# BypassBuddy
Instantly reveal where shortened URLs really go, skipping timers and redirect walls.

## What this is
BypassBuddy is a small work-in-progress toolkit for bypassing ad-based shorteners. The only implemented extractor today targets `ouo.io`/`ouo.press` and produces a direct destination URL without manual CAPTCHA solving. A Flask entrypoint and other extractor stubs are present but not yet wired up.

## Project layout
- [app/extractors/ouo.py](app/extractors/ouo.py) — working OUO bypass with automated reCAPTCHA token fetch.
- [app/app.py](app/app.py) — Flask skeleton; routes not implemented yet.
- [app/bb.py](app/bb.py) — placeholder for future shared helpers.
- [app/extractors/dotflix.py](app/extractors/dotflix.py) — placeholder for a Dotflix extractor.
- [app/extractors/lol.html](app/extractors/lol.html) — captured Dotflix page used for reference while building an extractor.

## Prerequisites
- Python 3.10+ (tested with CPython; PyPy not tried)
- `pip`
- libcurl-compatible environment (required by `curl-cffi` for browser impersonation)

## Setup
```bash
git clone https://github.com/<your-username>/BypassBuddy.git
cd BypassBuddy
python -m venv .venv
. .venv/Scripts/activate  # Windows PowerShell: . .venv/Scripts/Activate.ps1
pip install --upgrade pip
pip install requests curl-cffi beautifulsoup4 lxml
```

## Quick usage (OUO bypass)
Run the built-in test harness:

```bash
python app/extractors/ouo.py
```

Or import it in your own script:

```python
from app.extractors import ouo

final_url = ouo.bypass("https://ouo.io/Zu7Vs5")
print(final_url)
```

## How the OUO extractor works
1. Opens the OUO landing page with `curl_cffi.requests` while impersonating Chrome to mimic a real browser.
2. Scrapes hidden form fields (tokens) from the HTML via `BeautifulSoup`.
3. Generates a reCAPTCHA response by calling Google anchor/reload endpoints directly.
4. Submits the form twice to progress OUO’s redirect chain and returns the final `Location` header.

## Current limitations
- Flask server is not implemented; only the OUO extractor is usable today.
- No packaging or CLI yet; use Python imports or run the module directly.
- Extractors assume network access and may break if providers change their flows.

## Roadmap ideas
- Wire up a minimal Flask API (e.g., `/bypass` with target param).
- Add a CLI wrapper for quick one-off bypasses.
- Implement additional extractors (Dotflix, others) and shared logging/retry helpers.

## Legal and ethical note
Bypassing ad shorteners can violate terms of service for those sites. Use this code only on links you are authorized to access and in compliance with local law. The MIT license in [LICENSE](LICENSE) applies; the software is provided as-is without warranty.
