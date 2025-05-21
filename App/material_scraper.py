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
    item_data = []
    item_material_data = []
    unique_materials = set()

    urls = get_brand_urls(brand)

    # Safety file
    safety_filename = f"safety_{brand}.txt"
    with open(safety_filename, "w", encoding="utf-8") as safety_file:
        safety_file.write("item_id,item_name,brand,material,percentage,term\n")

    for url in urls:
        try:
            driver.get(url)
            handle_popups(driver, url)

            item_name = find_item_name(driver, url)
            materials = find_materials(driver, url)  # This returns list of (material, percentage, term)
            item_id = find_item_webid(driver, url)

            item_data.append((item_id, item_name, brand))

            for material_name, percentage, term in materials:
                unique_materials.add(material_name)
                item_material_data.append((item_id, material_name, percentage, term))

                # Append to safety file
                with open(safety_filename, "a", encoding="utf-8") as safety_file:
                    safety_file.write(f"{item_id},{item_name},{brand},{material_name},{percentage},{term}\n")
        # In case of error with a URL
        except:
            continue

    return item_data, item_material_data, unique_materials
    # hier ook 

def brand_data():
    """
    Accumulates overall datasets and saves data to database
    """
    # brands = get_brands()
    brands = get_brands()
    all_item_data = []
    all_item_material_data = []
    all_unique_materials = set()

    driver = initialize_driver()

    for brand in brands:
        filename = f"urls_{brand}.txt"
        with open(filename, "r", encoding="utf-8") as brand_file:
                # Execute the scraping functions over all links
                item_data, item_material_data, unique_materials = open_brand_links(brand, driver)

                # Update & extend all lists
                all_item_data.extend(item_data)
                all_item_material_data.extend(item_material_data)
                all_unique_materials.update(unique_materials)
        
    driver.quit()

    save_data_to_txt(all_item_data, all_item_material_data, brands, all_unique_materials)

def save_data_to_txt(item_data, item_material_data, brand_names, unique_materials):
    """
    Provides template to save data to database
    """
    # Material table
    with open("materials.txt", "w", encoding="utf-8") as mat_file:
        mat_file.write("material_name\n")
        for material in sorted(unique_materials):
            mat_file.write(f"{material}\n")

    # Item-Material table
    with open("item_materials.txt", "w", encoding="utf-8") as item_mat_file:
        item_mat_file.write("item_id,material,material_percentage,material_term\n")
        for item_id, material, perc, term in item_material_data:
            item_mat_file.write(f"{item_id},{material},{perc},{term}\n")

    # Items table
    with open("items.txt", "w", encoding="utf-8") as item_file:
        item_file.write("item_id,item_name,brand_name\n")
        for item_id, item_name, brand in item_data:
            item_file.write(f"{item_id},{item_name},{brand}\n")

    # Brands table isn't needed: use brands.txt

# Main execution
if __name__ == "__main__":
    brand_data()

"""
if __name__ == "__main__":
    driver = initialize_driver()
    website = 'https://www.zalando.nl/we-fashion-t-shirt-basic-brown-wf522o0u0-o11.html' #make this dynamic later, maybe input the brand they're trying to search here
    driver.get(website)
    handle_popups(driver, website)
    find_materials(driver, website)
"""