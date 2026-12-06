import os
import tempfile
import time
import unittest
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.common.by import By

FORM_HTML = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Registration - Password Confirmation Test</title>
  <style>
    body { font-family: Arial, sans-serif; max-width: 420px; margin: 40px auto; }
    label { display: block; margin-top: 12px; font-weight: bold; }
    input { width: 100%; padding: 8px; margin-top: 4px; box-sizing: border-box; }
    button { margin-top: 16px; padding: 10px 16px; cursor: pointer; }
    #errorMessage { color: red; margin-top: 12px; font-weight: bold; }
    #successMessage { color: green; margin-top: 12px; font-weight: bold; }
  </style>
</head>
<body>
  <h2>Account Registration</h2>
  <form id="registerForm">
    <label for="password">Password</label>
    <input type="password" id="password" name="password" required>

    <label for="confirmPassword">Confirm Password</label>
    <input type="password" id="confirmPassword" name="confirmPassword" required>

    <button type="submit" id="registerBtn">Register</button>
  </form>
  <p id="errorMessage"></p>
  <p id="successMessage"></p>

  <script>
    const form = document.getElementById("registerForm");
    const pwd = document.getElementById("password");
    const confirmPwd = document.getElementById("confirmPassword");
    const errorEl = document.getElementById("errorMessage");
    const successEl = document.getElementById("successMessage");

    confirmPwd.addEventListener("input", function () {
      confirmPwd.setCustomValidity("");
    });

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      errorEl.textContent = "";
      successEl.textContent = "";
      confirmPwd.setCustomValidity("");

      if (pwd.value !== confirmPwd.value) {
        confirmPwd.setCustomValidity("Passwords do not match.");
        confirmPwd.style.borderColor = "red";
        errorEl.textContent = "Error: Passwords do not match!";
      } else {
        confirmPwd.style.borderColor = "green";
        successEl.textContent = "Registration successful!";
      }
    });
  </script>
</body>
</html>
"""


class PasswordConfirmationTest(unittest.TestCase):
    def setUp(self):
        self.temp_file = tempfile.NamedTemporaryFile(
            mode="w", suffix=".html", delete=False, encoding="utf-8"
        )
        self.temp_file.write(FORM_HTML)
        self.temp_file.close()

        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.driver.get(Path(self.temp_file.name).as_uri())
        time.sleep(1)

    def tearDown(self):
        self.driver.quit()
        if os.path.exists(self.temp_file.name):
            os.remove(self.temp_file.name)

    def test_mismatched_passwords(self):
        driver = self.driver
        pwd_field = driver.find_element(By.ID, "password")
        confirm_field = driver.find_element(By.ID, "confirmPassword")

        pwd_field.send_keys("StrongPass@123")
        confirm_field.send_keys("DifferentPass@456")
        driver.find_element(By.ID, "registerBtn").click()
        time.sleep(1)

        error_text = driver.find_element(By.ID, "errorMessage").text
        success_text = driver.find_element(By.ID, "successMessage").text
        validation_msg = confirm_field.get_attribute("validationMessage")
        border_color = confirm_field.value_of_css_property("border-color")

        print("\n--- Task 21: Mismatched Passwords ---")
        print("Page error message:", error_text)
        print("Browser validationMessage:", validation_msg)
        print("Confirm field border-color:", border_color)

        self.assertIn("do not match", error_text.lower())
        self.assertIn("do not match", validation_msg.lower())
        self.assertEqual(success_text, "")

    def test_matching_passwords(self):
        driver = self.driver
        driver.find_element(By.ID, "password").send_keys("StrongPass@123")
        driver.find_element(By.ID, "confirmPassword").send_keys("StrongPass@123")
        driver.find_element(By.ID, "registerBtn").click()
        time.sleep(1)

        error_text = driver.find_element(By.ID, "errorMessage").text
        success_text = driver.find_element(By.ID, "successMessage").text

        print("\n--- Task 21: Matching Passwords ---")
        print("Page success message:", success_text)

        self.assertEqual(error_text, "")
        self.assertIn("successful", success_text.lower())


if __name__ == "__main__":
    unittest.main(verbosity=2)