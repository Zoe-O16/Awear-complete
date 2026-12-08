import requests
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import re
from link_scraper import *
from helpers import *
from time import sleep
from selenium.common.exceptions import TimeoutException, NoSuchElementException


def find_item_name(driver, website):
    elements = driver.find_elements(By.CSS_SELECTOR, 'h1 span span')
    item_name = elements[1].text.lower()

    print(item_name)
    return item_name

def get_accordion_pairs(driver, testid):
    """
    Returns (term, value) pairs from one of the product page's accordion sections.
    Reads textContent, so the section does not need to be opened (clicked) first
    and no generated CSS class names are needed.
    """
    try:
        section = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, f"div[data-testid='{testid}']"))
        )
    except TimeoutException:
        print(f"Section {testid} not found")
        return []

    pairs = []
    for row in section.find_elements(By.CSS_SELECTOR, "dl > div"):
        try:
            term = row.find_element(By.TAG_NAME, "dt").get_attribute("textContent").strip().lower()
            value = row.find_element(By.TAG_NAME, "dd").get_attribute("textContent").strip()
            pairs.append((term, value))
        except NoSuchElementException:
            continue
    return pairs


def find_item_webid(driver, website):
    """
    Finds the Zalando article number in the "about this product" section
    """
    for term, value in get_accordion_pairs(driver, "pdp-accordion-details"):
        if "artikelnummer" in term:
            return value
    return "0"


def find_materials(driver, website):
    """
    Scrapes the materials from the "material & care" section of a product page.
    Returns a list of (material, percentage, term) tuples
        terms indicate things like "materiaal buitenlaag:" and "voering:"
    """
    materials_found = []

    for material_term, material_string in get_accordion_pairs(driver, "pdp-accordion-material_care"):
        # Only keep rows that describe material composition (skip washing instructions etc.)
        if "%" not in material_string:
            continue

        # Split the string, e.g. "80% katoen, 20% polyester"
        materials_list = [mat.strip() for mat in material_string.lower().split(",")]

        # Check all materials and match percentages
        for mat in materials_list:
            match = re.match(r"(\d+(?:[.,]\d+)?)%\s*(.+)", mat)
            if match:
                percentage = float(match.group(1).replace(",", "."))
                material = match.group(2).strip()
            else:
                # In case there's no percentage data
                percentage = None
                material = mat.strip()

            materials_found.append((material, percentage, material_term))

    print(materials_found)
    return materials_found

def open_brand_links(brand, driver):
    """
    Executes scraping functions and collects data
    """

    urls = get_brand_urls(brand)

    for url in urls:
        try:
            driver.get(url)
            handle_popups(driver, url)

            item_name = find_item_name(driver, url)
            materials = find_materials(driver, url)
            item_id = find_item_webid(driver, url)

            for material_name, percentage, term in materials:
                # Append to scraped file
                scraped_filename = f"scraped.txt"
                with open(scraped_filename, "a", encoding="utf-8") as scraped_file:
                    scraped_file.write(f"{item_id},{item_name},{brand},{material_name},{percentage},{term}\n")

        # In case of error with a URL
        except:
            continue

def brand_data():
    """
    Initializes data file and loops through brands
    """
    brands = get_brands()

    driver = initialize_driver()

    # Initialize scraped file
    scraped_filename = f"scraped.txt"
    with open(scraped_filename, "w", encoding="utf-8") as scraped_file:
        scraped_file.write("item_id,item_name,brand,material,percentage,term\n")

    for brand in brands:
        filename = f"urls_{brand}.txt"
        with open(filename, "r", encoding="utf-8") as brand_file:
            open_brand_links(brand, driver)

    driver.quit()

# Main execution
if __name__ == "__main__":
    brand_data()

# Main execution for a singular site: left here for assessment
"""
if __name__ == "__main__":
    driver = initialize_driver()
    website = 'https://www.zalando.nl/we-fashion-t-shirt-basic-brown-wf522o0u0-o11.html' #make this dynamic later, maybe input the brand they're trying to search here
    driver.get(website)
    handle_popups(driver, website)
    find_materials(driver, website)
"""