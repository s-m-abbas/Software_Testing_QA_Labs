import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import ElementClickInterceptedException

driver = webdriver.Chrome()
try:
    driver.maximize_window()
    driver.implicitly_wait(10)
    driver.get("https://demoqa.com/dynamic-properties")
    driver.execute_script("document.querySelectorAll('#fixedban, footer').forEach(e => e.remove());")
    start = time.time()
    btn = driver.find_element(By.ID, "visibleAfter")
    print(f"Implicit wait: located '{btn.text}' after {time.time() - start:.2f}s")
    driver.execute_script("arguments[0].scrollIntoView({block:'center'});", btn)
    try:
        btn.click()
    except ElementClickInterceptedException:
        driver.execute_script("arguments[0].click();", btn)
    print("Clicked successfully.")
finally:
    driver.quit()