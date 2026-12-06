import os
import functools
import unittest
from datetime import datetime
from selenium import webdriver


def screenshot_on_failure(test_method):
    @functools.wraps(test_method)
    def wrapper(self, *args, **kwargs):
        try:
            return test_method(self, *args, **kwargs)
        except Exception:
            ts = datetime.now().strftime("%Y%m%d_%H%M%S")
            path = os.path.abspath(f"FAIL_{test_method.__name__}_{ts}.png")
            self.driver.save_screenshot(path)
            print("Failure screenshot saved:", path)
            raise
    return wrapper


class FailureScreenshotTests(unittest.TestCase):
    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()

    def tearDown(self):
        self.driver.quit()

    @screenshot_on_failure
    def test_title_passes(self):
        self.driver.get("https://www.python.org")
        self.assertIn("Python", self.driver.title)

    @screenshot_on_failure
    def test_title_fails_on_purpose(self):
        self.driver.get("https://www.python.org")
        self.assertIn("Definitely Not In Title", self.driver.title)


if __name__ == "__main__":
    unittest.main()