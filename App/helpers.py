import requests
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from selenium.webdriver.chrome.options import Options


def initialize_driver():
    """
    Opens the web driver with Chrome
    
    options = Options()
    options.add_argument("--headless=new")"""
    driver = webdriver.Chrome()
    driver.maximize_window()
    return driver

def handle_popups(driver, website):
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

def get_brand_urls(brand):
    """
    Gets the urls per brand text file
    """
    rows = []
    with open(f"urls_{brand}.txt", 'r', encoding='utf-8') as file:
        for line in file:
            rows.append(line.strip())
    return rows

def get_brands():
    """
    Gets the brand names from a text file and uses them as input for URL scraping
    """
    # Get brands from txt file
    with open("brands.txt", "r", encoding="utf-8") as file:
        brands = {line.strip() for line in file if line.strip()}
    
    return brands