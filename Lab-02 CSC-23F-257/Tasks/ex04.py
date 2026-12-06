from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://www.saucedemo.com")

username1 = driver.find_element(By.ID, "user-name")
print("Username found by ID")

username2 = driver.find_element(By.NAME, "user-name")
print("Username found by NAME")

username3 = driver.find_element(By.CLASS_NAME, "form_input")
print("Username found by CLASS NAME")

driver.quit()