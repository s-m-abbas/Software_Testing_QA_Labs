import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
try:
    driver.get("https://demoqa.com/dynamic-properties")
    driver.execute_script("document.querySelectorAll('#fixedban, footer').forEach(e => e.remove());")
    wait = WebDriverWait(driver, 15)

    start = time.time()
    btn = wait.until(EC.element_to_be_clickable((By.ID, "enableAfter")))
    print(f"enableAfter clickable after {time.time() - start:.2f}s")
    driver.execute_script("arguments[0].scrollIntoView({block:'center'});", btn)
    btn.click()

    start = time.time()
    wait.until(lambda d: "text-danger" in d.find_element(By.ID, "colorChange").get_attribute("class"))
    print(f"colorChange turned red after {time.time() - start:.2f}s")

    start = time.time()
    vis = wait.until(EC.visibility_of_element_located((By.ID, "visibleAfter")))
    print(f"visibleAfter visible after {time.time() - start:.2f}s")
    driver.execute_script("arguments[0].scrollIntoView({block:'center'});", vis)
    vis.click()
    print("All dynamic elements handled.")
finally:
    driver.quit()