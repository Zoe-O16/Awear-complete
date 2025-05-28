Application name: Awear

Student name:Zoë Oggel

Student number: 13383337


# Awear

This project is a web app that users can use to query data regarding the materials of fashion brands. 

The data is collected by a web scraper which extracts material composition data from fashion brand product pages, stores it in a database, and calculates sustainability scores based on material usage. 

As there is a lot of (mis)information reagrding sustainability and its many dimensions, it can be hard to navigate how to be a responsible consumer. 

The goal is to provide insights into how sustainable a brand's fabric choices are, focusing on the balance between natural and synthetic materials.

This app aims to help people figure out where to shop by providing insights with the following scores:
- The overall score: this score between 0 and 10 lets you know what we think of the brand,
- The synthetic score: this score calculates what percentage of all clothing items is synthetic
- The mixed fabrics score: this score lets you know how many synthetics are mixed into the items, on average
- The top 3 most used materials: this lets you know which materials are used most by the brand

---

## Features

- **Check brands:** Shows scores regarding the sustainability of brands based on user input, specifically reflecting their use of synthetic materials
- **Compare brands:** Compare the scores of two brands side-to-side
- **Find a brand:** Find a brand using filter settings for specific scores
- **Scoring system:** Returns an overall score, a rating, the % of synthetic materials, the average amount of materials mixed into the items, and the top 3 items
- **Web scraper:** Uses Sekenium ton navigate brands and items on Zalando, extracts names, IDs, and material compositions
- **Data Storage:** Saves scraped data into a relational database using Flask-SQLAlchemy with models for Brands, Items, Materials, and their many-to-many relationships.
- **About page:** SProvides extra context for the user

---

## App screenshots and usage

**Home page**

![Home Page](images/Awear11.png)

At the home page, a user can either insert a brand directly or navigate to check brands, find a brand, or the about page

**Check brands**

![Check brands page](images/A2.png)

At check brands, a user can insert a brand, which generates a score oevrview and a compare option

**Compare brands**

![Compare brands](images/A3.png)

If the compare option is selected, the user can view the scores of 2 brands side by side

**Find brands**

![Find brands](images/A4.png)

If navigated to find brands, the user can input filters and the app returns a list of adequate brands

**About page**

![About page](images/A5.png)

The about page provides more context and some resources for making sustainable fashion decisions

### Screencast

For a better overview of the usage of aware, watch the following video:
- https://video.uva.nl/media/Screen+Recording+2025-05-26+at+23.38.28/0_lisfdeja
---

## Project Structure

In `Project/App`:
- `app.py`: Contains all app functionalities
- `templates/`: Contains all html with integrated Jinja code
- `static/`: Contains all CSS as well as logo's and images used for the app
- `models.py`, `create.py`, `import.py`: Contains all cod enecessary for structured raw data
- `link_scraper.py`, `material_scraper.py`: Contain functionalities required to scrape the links and materials from Zalando  
- `filter_data.py`, `filter_urls.py`: Filter raw output from the scraping files
- `scraped.txt`, `scraped_filtered.txt`: Contain raw and filtered output from the material scraper
- `scores.py`: Calculates the scores used in the app
- `helpers.py`: Contains basic functions that are used a lot throughout the app such as getting a specific list or set from the database
- any `url_[brand}.txt`: Contains output & filtered output from the material scraper
- `requirements.txt`: Required packages for running the code

---

## Installation & Setup

1. **Clone the repository**

    ```bash
    git clone https://github.com/minprog-platforms/project-Zoe-O16
    ```
    Move to the directory where the repository is saved

2. **Install dependencies**

    Requirements

    ```bash
    pip install -r requirements.txt
    ```

    PostgreSQL

    ```bash
    brew install postgresql
    ```

    ```bash
    brew services start postgresql
    ```
    - This commands will launch PostgreSQL in the background. If you want to stop the program, just replace the word start with stop in the command above.
    
    ChromeDriver
    - Install a zip package for the right version of chrome [here](https://googlechromelabs.github.io/chrome-for-testing/)


3. **Setup the database**

    If the database has been created already:

    ```bash
    export DATABASE_URL="postgresql://localhost/brands"
    ```

    Otherwise:
    ```bash
    psql postgres
    ```
    ```bash
    CREATE DATABASE brands;
    ```
    ```bash
    \c brands
    ```

4. **Check the brands**

    In `brands.txt`, check if all brands you want to include in the database are there


5. **Scrape data**

    Note: the scraper works best when it is the displayed tab on your computer

    Scrape the links
    ```bash
    python link_scraper.py
    ```
    Filter the links
    ```bash
    python filter_urls.py
    ```
    Delete all `safety_urls_{brand}.txt` files if the scraping was successful (or keep them if it makes you happy) 
    Get the material data
    ```bash
    python material_scraper.py
    ```
    Filter the material data
    ```bash
    python filter_data.py
    ```

6. **Load the data into database**

    Create databases

    ```bash
    python create.py
    ```
    Import the data
    ```bash
    python create.py
    ```
    Check if the import was succesful
    ```bash
    psql brands
    ```

7. **Run the app**

    Run the app and start using Awear:

    ```bash
    flask run
    ```

---

## References and dependencies


## Dependencies

Libraries:
- **[Selenium](https://pypi.org/project/selenium/)** – Web scraping tool used for scraping Zalando product pages, used in material_scraper.py, helpers.py and link_scraper.py
- **[Chrome for testing](https://googlechromelabs.github.io/chrome-for-testing/)** - Chromedriver used to enable web scraping
- **[Flask](https://flask.palletsprojects.com/)** – Lightweight web framework for building the app interface
- **[time](https://docs.python.org/3/library/time.html)** – Python standard library module used to control scraping intervals and delays

Non-coding resources:
- **[Zalando](https://www.zalando.com/)** – Source of data (web scraping target), Copyright of Zalando and associated brands 2025
- **[Unsplash](https://unsplash.com/)** – Source of background shopping cart image
    - *"Photo by [Victoria Aleksandrova](https://unsplash.com/@vicaleksa)*
- **[Canva](https://www.canva.com/)** – Design tool used to create custom logo visuals
- **[Natural fibers article – ScienceDirect](https://www.sciencedirect.com/science/article/pii/S2590123023003985)**
- **[Google Fonts Embed Guide](https://fonts.google.com/specimen/Montserrat)** - Google fonts Montserrat
- **[Google Fonts Embed Guide](https://fonts.google.com/specimen/Quicksand)** - Google fonts Quicksand

Code segments:
- **[Scrolling with Selenium – Stack Overflow](https://stackoverflow.com/questions/68675254/how-can-i-scroll-down-using-selenium)** - Used in link_scraper.py lines 84-97
- **[SQLAlchemy: Cascade Delete – Stack Overflow](https://stackoverflow.com/questions/5033547/sqlalchemy-cascade-delete)** - Used in models.py line 30 & 43
- **[Using Flask sessions – GeeksforGeeks](https://www.geeksforgeeks.org/how-to-use-flask-session-in-python-flask/)** - Used in app.py line 22
- **[Match function in Python – Tutorialspoint](https://www.tutorialspoint.com/What-is-the-match-function-in-Python)** - material_scraper line 87-91
- **[SQLAlchemy filter by field in list (keep order) – Stack Overflow](https://stackoverflow.com/questions/29326297/sqlalchemy-filter-by-field-in-list-but-keep-original-order)** - import.py line 32 & 39
- **[Dropdown filter in Flask app – Stack Overflow](https://stackoverflow.com/questions/72819429/filter-with-drop-down-options-in-python-flask-app-with-javascript)** - search.html 11-16 & index.html 15-22
- **[Sort dictionaries in Python – GeeksforGeeks](https://www.geeksforgeeks.org/python-sort-python-dictionaries-by-key-or-value/)** 
- **[Google Fonts Embed Guide](https://fonts.google.com/selection/embed)** - layout.html 17-23
- **[YouTube Tutorial: Web Scraping with Selenium](https://www.youtube.com/watch?v=UOsRrxMKJYk&t=1173s) – Used for learning web scraping techniques**



