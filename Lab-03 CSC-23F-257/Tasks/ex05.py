from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
try:
    driver.maximize_window()
    driver.get("https://demoqa.com/automation-practice-form")
    driver.execute_script("document.querySelectorAll('#fixedban, footer').forEach(e => e.remove());")

    radios = driver.find_elements(By.CSS_SELECTOR, "input[name='gender']")
    print("Gender options found:", len(radios))

    def states():
        return [r.get_attribute("value") + "=" + str(r.is_selected()) for r in radios]

    print("Initial:", states())
    for i in (0, 1):
        name = radios[i].get_attribute("value")
        driver.find_element(By.CSS_SELECTOR, f"label[for='gender-radio-{i+1}']").click()
        print(f"After selecting {name}:", states())
        print("  Selected is", name, "->", "PASS" if radios[i].is_selected() else "FAIL")
        print("  Only one selected ->", "PASS" if sum(r.is_selected() for r in radios) == 1 else "FAIL")
finally:
    driver.quit()