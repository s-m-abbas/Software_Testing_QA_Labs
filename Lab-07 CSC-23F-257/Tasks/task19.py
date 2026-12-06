import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
try:
    driver.maximize_window()
    driver.get("https://demoqa.com/automation-practice-form")
    driver.execute_script("document.querySelectorAll('#fixedban, footer').forEach(e => e.remove());")

    submit_btn = driver.find_element(By.ID, "submit")
    driver.execute_script("arguments[0].scrollIntoView({block:'center'});", submit_btn)
    driver.execute_script("arguments[0].click();", submit_btn)
    time.sleep(1)

    for field_id in ("firstName", "lastName", "userNumber"):
        el = driver.find_element(By.ID, field_id)
        border = el.value_of_css_property("border-color")
        invalid = driver.execute_script("return !arguments[0].checkValidity();", el)
        msg = el.get_attribute("validationMessage")
        print(f"{field_id}: border={border} | invalid={invalid} | message={msg!r}")

    modal = driver.find_elements(By.ID, "example-modal-sizes-title-lg")
    print("Form submitted:", len(modal) > 0)
    print("Result:", "PASS" if len(modal) == 0 else "FAIL")
finally:
    driver.quit()