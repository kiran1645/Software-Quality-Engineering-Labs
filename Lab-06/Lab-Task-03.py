import unittest
from datetime import datetime
from selenium import webdriver
import time

class TimestampFailureTest(unittest.TestCase):
    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()

    def test_check_heading(self):
        try:
            self.driver.get("https://the-internet.herokuapp.com")
            time.sleep(2)
            assert "NonExistentText" in self.driver.page_source
        except AssertionError:
            ts = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"failure_{ts}.png"
            self.driver.save_screenshot(filename)
            print("Saved timestamped failure screenshot:", filename)
            raise

    def tearDown(self):
        self.driver.quit()

if __name__ == "__main__":
    unittest.main()
