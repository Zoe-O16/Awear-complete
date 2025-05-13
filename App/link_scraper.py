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
    page_count = 1
    

    while True:
        while True:
            try:
                element = scroll(driver, i)
                link = element.get_attribute("href")

                if link:
                    print("link found")
                    links.append(link)
                i += 1

                # logica hier klopt nog niet, moet stoppen als er geen links meer zijn. probeer later te debuggen met if else
                if len(links) == count:
                    print("No new links")
                    break

                count = len(links)

            except Exception as e:
                #deze error krijgt ie aan het eind
                print(f"Error at index {i}: {e}")
                break
        
        # Get the element for the next page
        nextpage_element = driver.find_element(By.CSS_SELECTOR, "nav a[title='Volgende pagina']")
        try:
            print("next page found")
            # Click to navigate to next page
            nextpage_element.click()
            page_count += 2
            # Reset index so the scroll function keeps working
            i = 0
            # Give the website time to load
            sleep(1)
        except:
            print("no next page")
            break
    
    """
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

            count = len(links)

        except Exception as e:
            #deze error krijgt ie aan het eind
            print(f"Error at index {i}: {e}")
            break
    """

    print(page_count)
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
        #dit stopt hij in de andere error
        #dus ik moet hiervoor zorgen dat het geen error is maar gewoon door vloeit i guess
        raise IndexError(f"No element at index {index}")

if __name__ == "__main__":
    driver = initialize_driver()
    website = "https://www.zalando.nl/balr/"
    get_urls(driver, website)


    #step n
    #   get brands from text files
    #step n + 1
    #   get brands from brand page

#Kijk naar json ipv text