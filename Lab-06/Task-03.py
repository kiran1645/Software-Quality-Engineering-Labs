import unittest
from selenium import webdriver


class ScreenshotTest(unittest.TestCase):
    def setUp(self):
        self.driver = webdriver.Chrome()

    def test_page_title(self):
        try:
            self.driver.get("https://www.google.com")
            assert "Google" in self.driver.title
        except AssertionError:
            self.driver.save_screenshot("failure_screenshot.png")
            raise

    def tearDown(self):
        self.driver.quit()


if __name__ == "__main__":
    unittest.main()