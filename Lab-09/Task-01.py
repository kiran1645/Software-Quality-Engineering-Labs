import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By

HTML = """
<form onsubmit="
  const v = Number(age.value);
  const ok = Number.isInteger(v) && v >= 18 && v <= 60;
  res.textContent = ok ? 'Accepted' : 'Error';
  return false;
">
  <input id="age" type="number">
  <button id="btn">Check</button>
  <p id="res"></p>
</form>
"""


class AgeEpBvaTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        opts = webdriver.ChromeOptions()
        opts.add_argument("--disable-gpu")
        opts.add_experimental_option("excludeSwitches", ["enable-logging"])
        cls.driver = webdriver.Chrome(options=opts)
        cls.driver.get("data:text/html;charset=utf-8," + HTML)

    @classmethod
    def tearDownClass(cls):
        cls.driver.quit()

    def test_ep_bva_age(self):
        cases = [
            ("TC01", 0, "Error"),
            ("TC02", 25, "Accepted"),
            ("TC03", 75, "Error"),
            ("TC04", 17, "Error"),
            ("TC05", 18, "Accepted"),
            ("TC06", 19, "Accepted"),
            ("TC07", 59, "Accepted"),
            ("TC08", 60, "Accepted"),
            ("TC09", 61, "Error"),
            ("TC10", -5, "Error"),
        ]
        for tc, val, expected in cases:
            with self.subTest(tc=tc, age=val):
                el = self.driver.find_element(By.ID, "age")
                el.clear()
                el.send_keys(str(val))
                self.driver.find_element(By.ID, "btn").click()
                actual = self.driver.find_element(By.ID, "res").text
                self.assertEqual(actual, expected)


if __name__ == "__main__":
    unittest.main(verbosity=2)

actual = self.driver.find_element(By.ID, "res").text
self.assertEqual(actual, expected)
print(f"\n{tc} | age={val} | expected={expected} | actual={actual} | Pass")