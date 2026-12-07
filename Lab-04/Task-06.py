from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://demoqa.com/alerts")
time.sleep(2)

driver.find_element(By.ID, "confirmButton").click()
alert = driver.switch_to.alert
alert.accept()
print("Result after Accept:", driver.find_element(By.ID, "confirmResult").text)

driver.find_element(By.ID, "confirmButton").click()
alert = driver.switch_to.alert
alert.dismiss()
print("Result after Dismiss:", driver.find_element(By.ID, "confirmResult").text)
driver.quit()
