from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)
try:
    driver.maximize_window()
    driver.get("https://demoqa.com/alerts")
    driver.execute_script("document.querySelectorAll('#fixedban, footer').forEach(e => e.remove());")

    driver.find_element(By.ID, "alertButton").click()
    wait.until(EC.alert_is_present())
    alert = driver.switch_to.alert
    print("Alert text:", alert.text)
    alert.accept()
    print("Alert accepted.\n")

    driver.find_element(By.ID, "confirmButton").click()
    wait.until(EC.alert_is_present())
    confirm = driver.switch_to.alert
    print("Confirm text:", confirm.text)
    confirm.dismiss()
    result = wait.until(EC.visibility_of_element_located((By.ID, "confirmResult")))
    print("Confirm page result:", result.text)
    assert "Cancel" in result.text, "Expected 'Cancel' in confirm result"
    print()

    name = "Syed Muhammad Abbas"
    driver.find_element(By.ID, "promtButton").click()
    wait.until(EC.alert_is_present())
    prompt = driver.switch_to.alert
    print("Prompt message:", prompt.text)
    prompt.send_keys(name)
    prompt.accept()
    result = wait.until(EC.visibility_of_element_located((By.ID, "promptResult")))
    print("Prompt response:", result.text)
    assert name in result.text, "Name missing from prompt result"
    print("\nAll three dialog types handled and verified.")
    driver.save_screenshot("lab04_result.png")
finally:
    driver.quit()