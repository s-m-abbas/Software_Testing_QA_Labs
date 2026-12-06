from selenium import webdriver
from selenium.webdriver.common.by import By
 
driver = webdriver.Chrome()
try:
    driver.maximize_window()
    driver.get("https://demoqa.com/automation-practice-form")
    driver.execute_script("document.querySelectorAll('#fixedban, footer').forEach(e => e.remove());")

    checkbox = driver.find_element(By.ID, "hobbies-checkbox-1")
    label = driver.find_element(By.CSS_SELECTOR, "label[for='hobbies-checkbox-1']")
    driver.execute_script("arguments[0].scrollIntoView({block:'center'});", label)

    initial = checkbox.is_selected()
    print("Initial state:", initial)

    label.click()
    after_first = checkbox.is_selected()
    print("After 1st click:", after_first, "->", "PASS" if after_first != initial else "FAIL")

    label.click()
    after_second = checkbox.is_selected()
    print("After 2nd click:", after_second, "->", "PASS" if after_second == initial else "FAIL")
finally:
    driver.quit()