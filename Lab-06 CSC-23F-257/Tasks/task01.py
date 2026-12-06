import os
import time
from selenium import webdriver

sites = {
    "wikipedia": "https://www.wikipedia.org",
    "python": "https://www.python.org",
    "example": "https://example.com",
}

driver = webdriver.Chrome()
try:
    driver.maximize_window()
    for name, url in sites.items():
        driver.get(url)
        time.sleep(2)
        path = os.path.abspath(f"screenshot_{name}.png")
        driver.save_screenshot(path)
        print("Saved:", path)
finally:
    driver.quit()