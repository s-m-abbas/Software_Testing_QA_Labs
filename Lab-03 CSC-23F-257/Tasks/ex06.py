from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

driver = webdriver.Chrome()
try:
    driver.maximize_window()
    driver.get("https://demoqa.com/select-menu")
    driver.execute_script("document.querySelectorAll('#fixedban, footer').forEach(e => e.remove());")

    dropdown = driver.find_element(By.ID, "oldSelectMenu")
    select = Select(dropdown)

    opts = [(o.text, o.get_attribute("value")) for o in select.options]
    print("Available options (text, value):", opts)

    text, _ = opts[2]
    select.select_by_visible_text(text)
    print("By visible text :", select.first_selected_option.text)

    select.select_by_index(5)
    print("By index (5)    :", select.first_selected_option.text)

    value = opts[7][1]
    select.select_by_value(value)
    print(f"By value ({value}) :", select.first_selected_option.text)
finally:
    driver.quit()