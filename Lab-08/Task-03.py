import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class ParamLoginTest(unittest.TestCase):
    URL = "https://the-internet.herokuapp.com/login"

    def setUp(self):
        o = webdriver.ChromeOptions()
        o.page_load_strategy = "eager"
        o.add_argument("--disable-gpu")
        o.add_experimental_option("excludeSwitches", ["enable-logging"])
        self.d = webdriver.Chrome(options=o)
        self.w = WebDriverWait(self.d, 15)

    def tearDown(self):
        self.d.quit()

    def test_combos(self):
        data = [
            ("tomsmith", "SuperSecretPassword!", "you logged into"),
            ("tomsmith", "wrong", "password is invalid"),
            ("baduser", "SuperSecretPassword!", "username is invalid"),
            ("", "", "username is invalid"),
        ]
        for u, p, exp in data:
            with self.subTest(u=u):
                self.d.get(self.URL)
                uf = self.w.until(EC.presence_of_element_located((By.ID, "username")))
                pf = self.d.find_element(By.ID, "password")
                uf.send_keys(u); pf.send_keys(p)
                btn = self.d.find_element(By.CSS_SELECTOR, "button[type=submit]")
                self.d.execute_script("arguments[0].click();", btn)
                msg = self.w.until(EC.visibility_of_element_located((By.ID, "flash"))).text.lower()
                self.assertIn(exp, msg)


if __name__ == "__main__":
    unittest.main(verbosity=2)