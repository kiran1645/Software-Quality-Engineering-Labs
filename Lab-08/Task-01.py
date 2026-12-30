import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def driver_opts():
    o = webdriver.ChromeOptions()
    o.page_load_strategy = "eager"
    o.add_argument("--disable-gpu")
    o.add_experimental_option("excludeSwitches", ["enable-logging"])
    return o


class Lab8TC(unittest.TestCase):
    URL = "https://the-internet.herokuapp.com/login"
    U, P = "tomsmith", "SuperSecretPassword!"

    def setUp(self):
        self.d = webdriver.Chrome(options=driver_opts())
        self.d.get(self.URL)
        self.w = WebDriverWait(self.d, 15)

    def tearDown(self):
        self.d.quit()

    def login(self, u, p):
        uf = self.w.until(EC.presence_of_element_located((By.ID, "username")))
        pf = self.d.find_element(By.ID, "password")
        uf.clear(); pf.clear()
        if u: uf.send_keys(u)
        if p: pf.send_keys(p)
        btn = self.d.find_element(By.CSS_SELECTOR, "button[type=submit]")
        self.d.execute_script("arguments[0].click();", btn)
        return self.w.until(EC.visibility_of_element_located((By.ID, "flash"))).text.lower()

    def test_tc01_valid(self): self.assertIn("you logged into", self.login(self.U, self.P))
    def test_tc02_bad_pass(self): self.assertIn("password is invalid", self.login(self.U, "wrong"))
    def test_tc03_bad_user(self): self.assertIn("username is invalid", self.login("wrong", self.P))
    def test_tc04_empty_user(self): self.assertIn("username is invalid", self.login("", self.P))
    def test_tc05_empty_pass(self): self.assertIn("password is invalid", self.login(self.U, ""))
    def test_tc06_both_empty(self): self.assertIn("username is invalid", self.login("", ""))
    def test_tc07_sqli(self): self.assertIn("username is invalid", self.login("' OR '1'='1", "x"))

    def test_tc08_max_len_fail(self):
        uf = self.w.until(EC.presence_of_element_located((By.ID, "username")))
        uf.send_keys("a" * 300)
        self.assertLessEqual(len(uf.get_attribute("value")), 50, "No maxlength limit")

    def test_tc09_case_sensitive_fail(self):
        self.assertIn("you logged into", self.login("TOMSMITH", self.P))

    def test_tc10_remember_me_fail(self):
        self.assertTrue(len(self.d.find_elements(By.CSS_SELECTOR, "input[type=checkbox]")) > 0, "No Remember Me")


if __name__ == "__main__":
    unittest.main(verbosity=2)