from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
try:
    driver.maximize_window()
    driver.get("https://demoqa.com/automation-practice-form")
    driver.execute_script("document.querySelectorAll('#fixedban, footer').forEach(e => e.remove());")

    phone = driver.find_element(By.ID, "userNumber")
    phone.send_keys("abcdefghij")

    value = phone.get_attribute("value")
    invalid = driver.execute_script("return !arguments[0].checkValidity();", phone)
    border = phone.value_of_css_property("border-color")

    print("Typed: abcdefghij")
    print("Field value:", repr(value))
    print("Field invalid:", invalid)
    print("Border color:", border)
    print("Result:", "PASS" if value == "" or invalid else "FAIL")
finally:
    driver.quit()