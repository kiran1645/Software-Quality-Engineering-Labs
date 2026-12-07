from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://demoqa.com/automation-practice-form")
time.sleep(2)
# Fill form fields
driver.find_element(By.ID, "firstName").send_keys("Kiran")
driver.find_element(By.ID, "lastName").send_keys("Kumari")
driver.find_element(By.ID, "userEmail").send_keys("kiran@example.com")
driver.find_element(By.XPATH, '//label[@for="gender-radio-2"]').click()
driver.find_element(By.ID, "userNumber").send_keys("3001234567")
# Verify entered values
print("First Name entered:", driver.find_element(By.ID, "firstName").get_attribute("value"))
print("Last Name entered:", driver.find_element(By.ID, "lastName").get_attribute("value"))
driver.quit()