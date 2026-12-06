from selenium import webdriver

driver = webdriver.Chrome()

driver.get("https://www.google.com")

before_refresh = driver.title

driver.refresh()

after_refresh = driver.title

print("Before Refresh:", before_refresh)
print("After Refresh:", after_refresh)

if before_refresh == after_refresh:
    print("Title remained the same")
else:
    print("Title changed")
driver.quit()