# Awear

Awear is a small Flask web app that scores fashion brands on how many synthetic materials they use. The data comes from a Selenium scraper that collects product material compositions from an e-commerce website.

It was originally made for the programming project course in 2025 and is kept runnable so it can be used as a teaching example. The original project write-up is in [`Submission/README.md`](https://github.com/Zoe-O16/Awear-complete/blob/main/Submission/README.md).

Live site: https://awear.vercel.app

## What you need

- **Python 3.10 or newer.** Check this with `python3 --version`.
- **Git.** Check this with `git --version`.
- **Google Chrome.** You only need it for the scraper. Selenium downloads the matching ChromeDriver for you.

The commands below are for macOS and Linux. On Windows, use `py` instead of `python3`, and `.venv\Scripts\activate` instead of `source .venv/bin/activate`.

## Quick start (run the app)

The repo includes a ready-made SQLite database (`App/awear.db`), so you don't need to install a database or run the scraper.

1. Clone the repository and go into the app folder:

    ```bash
    git clone https://github.com/Zoe-O16/Awear-complete.git
    ```
    ```bash
    cd Awear-complete/App
    ```

2. Create and activate a virtual environment:

    ```bash
    python3 -m venv .venv
    ```
    ```bash
    source .venv/bin/activate
    ```

3. Install the dependencies:

    ```bash
    pip install -r requirements.txt
    ```

4. Start the app:

    ```bash
    flask run --port 5050
    ```

5. Open http://127.0.0.1:5050 and try a brand such as `nike` or `patagonia`. Press `Ctrl+C` in the terminal to stop the app.

### Run the whole website (optional)

To run the landing page, the original version, the improved version and this tutorial together, run these commands from the repository root (`Awear-complete`):

```bash
cd ..
```
```bash
pip install -r requirements.txt
```
```bash
PORT=5050 python api/index.py
```

## How the project fits together

| File | What it does |
| --- | --- |
| `link_scraper.py` | Opens a brand's page on the shop and collects product links into `urls_<brand>.txt` |
| `filter_urls.py` | Removes links that aren't products of that brand |
| `material_scraper.py` | Visits every product link and writes its materials to `scraped.txt` |
| `filter_data.py` | Cleans `scraped.txt` into `scraped_filtered.txt` |
| `models.py` | Database tables: brands, items, materials and the link between them |
| `create.py` / `import.py` | Create the tables and load `scraped_filtered.txt` into the database |
| `scores.py` | Calculates the scores shown in the app |
| `app.py` + `templates/` + `static/` | The Flask web app |

The pipeline is: **links → filter → materials → filter → database → app**.

## Tutorial: scrape your own data

The scraper opens a real Chrome window and clicks through the shop, so it takes a while (about 2 to 4 seconds per product). Keep the window visible while it runs.

### 1. Set up

If you haven't done the quick start yet, run these first:

```bash
git clone https://github.com/Zoe-O16/Awear-complete.git
```
```bash
cd Awear-complete/App
```
```bash
python3 -m venv .venv
```
```bash
source .venv/bin/activate
```
```bash
pip install -r requirements.txt
```

If you already did the quick start, go to the app folder and activate the environment again:

```bash
cd Awear-complete/App
```
```bash
source .venv/bin/activate
```

Run every command below from inside the `App/` folder, because the scripts read and write files there.

### 2. Choose the brands

`brands.txt` has one brand per line, written the way it appears in the shop's URLs, for example `the-north-face`. See which brands are in it now:

```bash
cat brands.txt
```

Add a brand (replace `patagonia` with the brand you want):

```bash
echo "patagonia" >> brands.txt
```

Or open the file in a text editor:

```bash
open -e brands.txt
```

### 3. Collect product links

This creates `urls_<brand>.txt` for each brand, with up to about 650 links:

```bash
python link_scraper.py
```

Then remove links that aren't products of that brand:

```bash
python filter_urls.py
```

`urls_safety_<brand>.txt` is a backup written while scraping. Once the links look good, you can delete the backups:

```bash
rm urls_safety_*.txt
```

### 4. Collect materials

This visits every product link and starts a new `scraped.txt` (an earlier file is overwritten):

```bash
python material_scraper.py
```

Then clean the data into `scraped_filtered.txt`:

```bash
python filter_data.py
```

Check the first lines of the result:

```bash
head scraped_filtered.txt
```

### 5. Load the database and run the app

Recreate the tables. **This wipes the existing data in `awear.db`**:

```bash
python create.py
```

Load the scraped data:

```bash
python import.py
```

Start the app and open http://127.0.0.1:5050:

```bash
flask run --port 5050
```

### Using PostgreSQL instead of SQLite (optional)

Install and start PostgreSQL on macOS:

```bash
brew install postgresql
```
```bash
brew services start postgresql
```

Create the database:

```bash
createdb brands
```

Point the app at it. Set this in every terminal you use before running `create.py`, `import.py` or `flask run`:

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

Product data © the respective shop and brands, used for educational purposes only. See [`Submission/README.md`](https://github.com/Zoe-O16/Awear-complete/blob/main/Submission/README.md) for the full list of references.
