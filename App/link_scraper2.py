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


def get_urls(driver, website):
    """
    Gets the URLs from a brand page
    """

    driver.get(website)
    handle_popups(driver)
    print("handled popups")

    """
    link_elements = driver.find_elements(By.CSS_SELECTOR, "article a[data-card-type='media']")
    print("found elements")

    urls = []

    for link in link_elements[:50]:
        
        print("individual link")
        url = link.get_attribute("href")
        print("url acquired")
        urls.append(url)
    """
    links = []
    i = 0
    page_count = 0
    nextpage_element = driver.find_element(By.CSS_SELECTOR, "nav [aria-label='Navigeer tussen de de pagina\'s'] a [title='Volgende pagina']")
    
    while True:
        try:
            # Scroll through page and collect article links
            element = scroll(driver, i)
            link = element.get_attribute("href")
            print("link able to check")

            # If an article link is found, append it into the list
            if link:
                print("link found")
                links.append(link)

            else:
                print("No new link at index")

            i += 1
            
        except Exception as e:
            print("no more links", e)
            if nextpage_element:
                print("next page found")
                nextpage_element.getAttribute("href").click()
                page_count += 1
                # Reset index so the scroll function keeps working
                i = 0
            else:
                print("no next page")
                break

        print(links)

def scroll(driver, index):
    action = ActionChains(driver)
    link_elements = driver.find_elements(By.CSS_SELECTOR, "article a[data-card-type='media']")

    # Scroll through page using the index 
    if index < len(link_elements):
        element = link_elements[index]
        action.move_to_element(element).perform()
        sleep(.5)
        return element
    else:
        raise IndexError(f"No element at index {index}")

if __name__ == "__main__":
    driver = initialize_driver()
    website = "https://www.zalando.nl/mango/"
    get_urls(driver, website)
