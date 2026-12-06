from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
try:
    driver.maximize_window()
    driver.get("https://demoqa.com/automation-practice-form")
    driver.execute_script("""
        document.querySelectorAll('#fixedban, footer').forEach(e => e.remove());
    """)

    driver.find_element(By.ID, "firstName").send_keys("Syed Muhammad")
    driver.find_element(By.ID, "lastName").send_keys("Abbas")
    driver.find_element(By.ID, "userEmail").send_keys("smabbas800@gmail.com")

    driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-1']").click()
    driver.find_element(By.ID, "userNumber").send_keys("3152777829")

    expected = {
        "firstName": "Syed Muhammad", "lastName": "Abbas",
        "userEmail": "smabbas800@gmail.com", "userNumber": "3152777829",
    }
    for field_id, exp in expected.items():
        actual = driver.find_element(By.ID, field_id).get_attribute("value")
        print(f"{field_id}: {actual!r} ->", "PASS" if actual == exp else "FAIL")

    selected = driver.find_element(By.ID, "gender-radio-1").is_selected()
    print("Gender 'Male' selected ->", "PASS" if selected else "FAIL")
finally:
    driver.quit()