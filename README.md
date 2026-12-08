# Awear

Awear is a small Flask web app that scores fashion brands on how many synthetic materials they use. The data comes from a Selenium scraper that collects product material compositions from Zalando.nl.

It was built as a bachelor programming project (2025) and is kept runnable so it can be used as a teaching example. The original project write-up is in [`Submission/README.md`](Submission/README.md).

## Quick start (run the app)

You need Python 3.10 or newer. The repo includes a ready-made SQLite database (`App/awear.db`), so you don't need to install a database or run the scraper.

```bash
cd App
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
flask run
```

Open http://127.0.0.1:5000 and try a brand such as `nike` or `patagonia`. On a Mac, port 5000 is sometimes taken by AirPlay. If so, use `flask run --port 5050`.

To run the whole website (landing page, original version, improved version and this tutorial), run this from the repository root:

```bash
pip install -r requirements.txt
PORT=5050 python api/index.py
```

## How the project fits together

| File | What it does |
| --- | --- |
| `link_scraper.py` | Opens a brand's Zalando page and collects product links into `urls_<brand>.txt` |
| `filter_urls.py` | Removes links that aren't products of that brand |
| `material_scraper.py` | Visits every product link and writes its materials to `scraped.txt` |
| `filter_data.py` | Cleans `scraped.txt` into `scraped_filtered.txt` |
| `models.py` | Database tables: brands, items, materials and the link between them |
| `create.py` / `import.py` | Create the tables and load `scraped_filtered.txt` into the database |
| `scores.py` | Calculates the scores shown in the app |
| `app.py` + `templates/` + `static/` | The Flask web app |

The pipeline is: **links → filter → materials → filter → database → app**.

## Tutorial: scrape your own data

The scraper opens a real Chrome window and clicks through Zalando, so it takes a while (about 2 to 4 seconds per product). Keep the window visible while it runs.

### 1. Requirements

- Google Chrome installed. Selenium downloads the matching ChromeDriver for you, so you don't need to install it yourself.
- The virtual environment from the quick start, activated.
- Run every command below from inside the `App/` folder, because the scripts read and write files there.

### 2. Choose the brands

Edit `brands.txt`, with one brand per line, written the way it appears in Zalando URLs. For example, `the-north-face` comes from `zalando.nl/dameskleding/the-north-face/`.

### 3. Collect product links

```bash
python link_scraper.py
python filter_urls.py
```

This creates `urls_<brand>.txt` for each brand (up to about 650 links). `urls_safety_<brand>.txt` is a backup written while scraping, which you can delete afterwards.

### 4. Collect materials

```bash
python material_scraper.py
python filter_data.py
```

`material_scraper.py` starts a new `scraped.txt` on every run (an earlier file is overwritten), then fills it with one row per material.

### 5. Load the database and run the app

```bash
python create.py     # warning: wipes and recreates the tables
python import.py
flask run
```

### Using PostgreSQL instead of SQLite (optional)

Set `DATABASE_URL` before running `create.py`, `import.py` or `flask run`:

```bash
export DATABASE_URL="postgresql://localhost/brands"
```

## When the scraper breaks

Websites change their HTML, which is the most common reason a scraper stops working. When that happens:

1. Open a product page in Chrome, right-click the material section and choose **Inspect**.
2. Look for stable hooks such as `data-testid` attributes, not generated class names like `qMOFyE`, because those change with every release.
3. Update the selectors in `material_scraper.py` (`get_accordion_pairs`) or `link_scraper.py`.

Old product links also disappear over time. A link that no longer works is skipped.

## Credits

Data from [Zalando](https://www.zalando.nl). © Zalando and the respective brands. The data is for educational use only. See [`Submission/README.md`](Submission/README.md) for the full list of references.
# Awear-complete
