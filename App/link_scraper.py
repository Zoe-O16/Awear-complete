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
    prev_count = 0

    while True:
        try:
            element = scroll(driver, i)
            link = get_link(element)
            if link:
                links.append(link)
            i += 1

            if len(links) == prev_count:
                print("No new links")
                break
            prev_count = len(links)

        except Exception as e:
            print(f"Error at index {i}: {e}")
            break

    print(links)

def get_link(element):
    try:
        element.get_attribute("href")
    except:
        return None

def scroll(driver, index):
    action = ActionChains(driver)
    link_elements = driver.find_elements(By.CSS_SELECTOR, "article a[data-card-type='media']")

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


    #step n
    #   get brands from text files
    #step n + 1
    #   get brands from brand page
