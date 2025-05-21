import requests
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import re
from link_scraper import *
from helpers import *
from time import sleep


def find_item_name(driver, website):
    elements = driver.find_elements(By.CSS_SELECTOR, 'h1 span span')
    item_name = elements[1].text.lower()

    print(item_name)
    return item_name

def find_item_webid(driver, website):
    try:
        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//h2//button[contains(@aria-expanded, 'false')]"))
        )
        sections = driver.find_elements(By.XPATH, "//h2//button[contains(@aria-expanded, 'false')]")
        sections[0].click()  # Open the "about this product" section
        print("About section found", sections[1])
    except Exception as e:
        print("Error opening the section:", e)
        return
    
    try:
        sleep(1)
        # Get all term/definition pairs
        article_section = driver.find_element(By.CSS_SELECTOR, "div[data-testid='pdp-accordion-details']")
        pairs = article_section.find_elements(By.CSS_SELECTOR, ".qMOFyE")

        for pair in pairs:
            try:
                term = pair.find_element(By.XPATH, ".//dt").text.strip()
                value = pair.find_element(By.XPATH, ".//dd").text.strip()
                if "Artikelnummer" in term:
                    print("Artikelnummer found:", value)
                    return value
            except Exception as inner_e:
                print("Skipping one pair due to error:", inner_e)
                continue

        return "0"

    except:
        return "0"

def find_materials(driver, website):
    """
    Functie die navigeert van brand overview page naar brand page naar individuele items, en daar de materialen van scraped
    """

    try:
        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//h2//button[contains(@aria-expanded, 'false')]"))
        )
        material_section = driver.find_element(By.XPATH, "//h2//button[contains(@aria-expanded, 'false')]")
        material_section.click()  # Open the material & care section
    except Exception as e:
        print("Error opening the material section:", e)
        return


    # Find the elements
    materials_found = []
    material_elements = driver.find_elements(By.CSS_SELECTOR, "div[data-testid=pdp-accordion-material_care] .qMOFyE")

    # Iterate over material values    
    for element in material_elements:
        try:
            # Finds material terms and values
                #   Terms indicate things like "materiaal buitenlaag" and "voering"
                #   Values indicate the fabric type   
            material_term = element.find_element(By.XPATH, ".//dt[contains(@role, 'term')]").text.strip().lower()
            material_value = element.find_element(By.XPATH, ".//dd[contains(@role, 'definition')]")
            print("materials found")

            # Get the string and split it
            material_string = material_value.text.strip().lower()
            materials_list = [mat.strip() for mat in material_string.split(',')]
            print("material list found")

            # Check all materials and match percentages. 
            for mat in materials_list:
                match = re.match(r'(\d+)%\s*(.+)', mat)
                if match:
                    percentage = float(match.group(1))
                    material = match.group(2).strip()

                else:
                    # In case there's no percentage data
                    percentage = None  # or 0.0 if preferred
                    material = mat.strip()
                
                materials_found.append((material, percentage, material_term))
                print(materials_found)
        except:
            print("Error extracting materials")
    # sla dit ook apart op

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
    Accumulates overall datasets and saves data to database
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