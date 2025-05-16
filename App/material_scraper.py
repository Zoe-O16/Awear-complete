import requests
from bs4 import BeautifulSoup
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import re
import pandas as pd


def initialize_driver():
    """
    Opens the web driver with Chrome
    """
    driver = webdriver.Chrome()
    driver.maximize_window()
    return driver

def handle_popups(driver):
    """
    Handles  popups: cookie consent banner
    """

    # Try except route to avoid errors in case button has already been clicked
    try:
        # Find shadowroot element
        usercentrics = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, 'usercentrics-root'))
            )

        shadow_root = usercentrics.shadow_root

        # Surpass shadowroot element
        button_container = WebDriverWait(shadow_root, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "div[data-testid='uc-buttons-container']"))
        )

        # Locate buttons and click button
        buttons = button_container.find_elements(By.CSS_SELECTOR, "button")

        # Click button if its available
        buttons[1].click()
    
    except (TimeoutException, NoSuchElementException):
        print("No cookie popup found or already accepted.")

def find_brand_name(driver, website):
    element = driver.find_element(By.CSS_SELECTOR, 'h1 div a')
    brand = driver.get_attribute('title')

    return brand

def find_item_name(driver, website):
    elements = driver.find_elements(By.CSS_SELECTOR, 'h1 span span')
    item_name = elements[1].text

    return item_name


def find_item_id(driver, website):

    try:
        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//h2//button[contains(@aria-expanded, 'false')]"))
        )
        material_section = driver.find_element(By.XPATH, "//h2//button[contains(@aria-expanded, 'false')]")
        material_section.click()  # Open the material & care section
        print("Material section found:", material_section)
    except Exception as e:
        print("Error opening the material section:", e)
        return
    
    

def find_materials(driver, website):
    """
    Functie die navigeert van brand overview page naar brand page naar individuele items, en daar de materialen van scraped
    """
    #scrape item ID!!!

    try:
        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//h2//button[contains(@aria-expanded, 'false')]"))
        )
        material_section = driver.find_element(By.XPATH, "//h2//button[contains(@aria-expanded, 'false')]")
        material_section.click()  # Open the material & care section
        print("Material section found:", material_section)
    except Exception as e:
        print("Error opening the material section:", e)
        return
    
    # Extract all material information
    materials = []


    # Find the elements
    material_elements = driver.find_elements(By.CSS_SELECTOR, "div[data-testid=pdp-accordion-material_care] .qMOFyE")
    print("Material elements found:", len(material_elements))

    # Iterate over material values
        
        #   Terms indicate things like "materiaal buitenlaag" and "voering"
        #   Values indicate the fabric type
    for element in material_elements:
        try:
            # Finds material terms and values
            material_term = element.find_element(By.XPATH, ".//dt[contains(@role, 'term')]")
            material_value = element.find_element(By.XPATH, ".//dd[contains(@role, 'definition')]")

            # Get the string
            material_string = material_value.text.strip().lower()
            print(f"Material string found: {material_string}")
            # If the material string contains multiple materials
            if ',' in material_string:
                # Split the string into individual materials by the comma
                materials_list = [mat.strip() for mat in material_string.split(',')]
                for mat in materials_list:
                    # Remove percentages using regex
                    #keep them! only the numbers though per material and pass them as an integer
                    material_name = re.sub(r'\d+%', '', mat).strip()
                    materials.append(material_name)
            # In case of one material
            else:
                # Remove percentages using regex
                material_name = re.sub(r'\d+%', '', material_string).strip()
                materials.append(material_name)

        except Exception as e:
            print("Error extracting materials:", e)
    
    # Print the materials
        #zorg ervoor dat ie zoveel materialen als er zijn kopieert
    if materials:
        print("Materials Found:")
        for mat in materials:
            print(mat)
    else:
        print("No materials found.")
    
    #per item materials ook weer leeghalen
    # return text string of material percentages and names? idk hwo to do this
    # pd.DataFrame({'brand': brand, 'item_id': item_id, 'materials': materials,  'material_count': material_count})

def brand_data(driver):
    """saves data to database"""

    driver = initialize_driver()
    driver.get(website)
    handle_popups(driver)
    website = 'https://www.zalando.nl/mango-bodywarmer-black-m9121u1qa-q11.html' #make this dynamic later, maybe input the brand they're trying to search here
    find_materials(driver, website)
    find_item_id(driver, website)
    

# Main execution
if __name__ == "__main__":
    driver = initialize_driver()  # Get the driver
    # Doe hier vanuit txt file
    website = 'https://www.zalando.nl/mango-bodywarmer-black-m9121u1qa-q11.html' #make this dynamic later, maybe input the brand they're trying to search here
    find_materials(driver, website)
    find_item_id(driver, website)

    # dus per website krijg je 1 naam, 1 brand, maar meerdere materials & percentages
    # for material in materials, save ...
