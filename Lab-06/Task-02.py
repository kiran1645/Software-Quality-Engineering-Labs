from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
try:
    driver.get("https://www.google.com")

    # Locate the logo element. Verify the locator in DevTools
    # if the website changes its HTML.
    logo = driver.find_element(By.ID, "hplogo")
    logo.screenshot("google_logo.png")
    print("Element screenshot saved.")
finally:
    driver.quit()