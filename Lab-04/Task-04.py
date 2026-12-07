from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://demoqa.com/alerts")
time.sleep(2)

driver.find_element(By.ID, "confirmButton").click()
alert = driver.switch_to.alert
alert.dismiss()

result = driver.find_element(By.ID, "confirmResult").text
print("Result text after dismiss:", result)

driver.quit()
