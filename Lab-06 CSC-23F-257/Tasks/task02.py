import os
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException

driver = webdriver.Chrome()
try:
    driver.maximize_window()
    driver.get("https://www.python.org")
    time.sleep(2)
    locators = [
        (By.ID, "header"),
        (By.CSS_SELECTOR, "header.main-header"),
        (By.TAG_NAME, "header"),
    ]
    header = None
    for loc in locators:
        try:
            header = driver.find_element(*loc)
            print("Header found with locator:", loc)
            break
        except NoSuchElementException:
            continue
    if header is None:
        raise SystemExit("Header not found.")
    path = os.path.abspath("header_only.png")
    header.screenshot(path)
    print("Header screenshot saved:", path)
finally:
    driver.quit()