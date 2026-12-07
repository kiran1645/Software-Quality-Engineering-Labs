from selenium import webdriver
from selenium.webdriver.common.by import By
import time
driver = webdriver.Chrome()
driver.get("https://demoqa.com/automation-practice-form")
time.sleep(2)
radio1 = driver.find_element(By.XPATH, '//label[@for="gender-radio-1"]')
radio2 = driver.find_element(By.XPATH, '//label[@for="gender-radio-2"]')
radio1.click()
print("Gender 1 selected status:", driver.find_element(By.ID, "gender-radio-1").is_selected())
radio2.click()
print("Gender 2 selected status:", driver.find_element(By.ID, "gender-radio-2").is_selected())
print("Gender 1 selected after selecting Gender 2:", driver.find_element(By.ID, "gender-radio-1").is_selected())

driver.quit()
