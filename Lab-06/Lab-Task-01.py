from selenium import webdriver
import time

sites = [
    ("https://www.wikipedia.org", "site1_wikipedia.png"),
    ("https://www.python.org", "site2_python.png"),
    ("https://the-internet.herokuapp.com", "site3_herokuapp.png"),
]

driver = webdriver.Chrome()

try:
    driver.maximize_window()
    for url, filename in sites:
        driver.get(url)
        time.sleep(10)
        driver.save_screenshot(filename)
        print("Saved:", filename)
finally:
    driver.quit()
