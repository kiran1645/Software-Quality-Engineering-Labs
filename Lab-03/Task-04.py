from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/checkboxes")
time.sleep(2)

checkbox = driver.find_element(By.XPATH, '//input[@type="checkbox"][1]')

print("Initial state:", checkbox.is_selected())

checkbox.click()
print("State after first click:", checkbox.is_selected())

checkbox.click()
print("State after second click:", checkbox.is_selected())

driver.quit()
