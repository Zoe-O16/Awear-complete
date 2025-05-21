import requests
from bs4 import BeautifulSoup
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from material_scraper import *
from selenium.webdriver.common.action_chains import ActionChains
from time import sleep
import csv
from helpers import *


def get_urls(driver, website, brand_name):
    """
    Gets the URLs from a brand page
    """

    driver.get(website)
    handle_popups(driver, website)
    print("handled popups")

    
    links = []
    i = 0
    count = 0
    page_count = 1
    
    with open(f"urls_safety_{brand_name}.txt", "a", encoding="utf-8") as f:
        while True:
            while True:
                try:
                    element = scroll(driver, i)
                    link = element.get_attribute("href")

                    if link:
                        print("link found")
                        links.append(link)
                        f.write(link + "\n")
                        
                    i += 1

                    # I dont know what this does anymore but it doesnt work without it :)
                    if len(links) == count:
                        print("No new links")
                        break

                    # Max 500 links
                    if len(links) >= 650:
                        break

                except Exception as e:
                # End of page
                    print(f"All elements iterated")
                    break
        
            
            # Max 500 links
            if len(links) >= 650:
                break
            # Get the element for the next 
            nextpage_element = driver.find_element(By.CSS_SELECTOR, "nav a[title='Volgende pagina']")
            try:
                print("next page found")
                # Click to navigate to next page
                nextpage_element.click()
                page_count += 2
                # Reset index so the scroll function keeps working
                i = 0
                # Give the website time to load
                sleep(1.5)
            except:
                print("no next page")
                break

    print(page_count)
    print(len(links))

    with open(f"urls_{brand_name}.txt", "a", encoding="utf-8") as f:
        for link in links:
            f.write(link + "\n")

    print("export to text file done")
    driver.close()


def scroll(driver, index):
    """
    Scrolls through the page in order to load dynamic elements
    """
    action = ActionChains(driver)
    link_elements = driver.find_elements(By.CSS_SELECTOR, "article a[data-card-type='media']")

    if index < len(link_elements):
        element = link_elements[index]
        action.move_to_element(element).perform()
        sleep(.5)
        return element
    else:
        raise IndexError(f"No element at index {index}")
    


def store_urls():
    """Execute all necessary functions and loo[ through brands to store urls"""
    brands = get_brands()
    driver = initialize_driver()
    for i in brands:
        brand_name = i.lower()
        website = f"https://www.zalando.nl/dameskleding/{brand_name}"
        get_urls(driver, website, brand_name)
    
    driver.quit()

if __name__ == "__main__":
    store_urls()