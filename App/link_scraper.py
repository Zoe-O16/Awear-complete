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
    count = 0

    while True:
        try:
            element = scroll(driver, i)
            link = element.get_attribute("href")
            print("link able to check")

            if link:
                print("link found")
                links.append(link)
            i += 1

            if len(links) == count:
                print("No new links")
                break

                # go to next page
            count = len(links)

        except Exception as e:
            #deze error krijgt ie aan het eind
            print(f"Error at index {i}: {e}")
            break



    print(links)

def scroll(driver, index):
    action = ActionChains(driver)
    link_elements = driver.find_elements(By.CSS_SELECTOR, "article a[data-card-type='media']")

    if index < len(link_elements):
        element = link_elements[index]
        action.move_to_element(element).perform()
        sleep(.5)
        return element
    else:
        #sad 
        raise IndexError(f"No element at index {index}")

    


if __name__ == "__main__":
    driver = initialize_driver()
    website = "https://www.zalando.nl/mango/"
    get_urls(driver, website)


    #step n
    #   get brands from text files
    #step n + 1
    #   get brands from brand page

#Kijk naar json ipv text