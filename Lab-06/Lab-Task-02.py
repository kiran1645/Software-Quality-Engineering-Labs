from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

try:
    driver.get("https://www.python.org")
    driver.maximize_window()
    time.sleep(2)

    header = driver.find_element(By.TAG_NAME, "header")
    header.screenshot("header_screenshot.png")
    print("Header screenshot saved: header_screenshot.png")
finally:
    driver.quit()
