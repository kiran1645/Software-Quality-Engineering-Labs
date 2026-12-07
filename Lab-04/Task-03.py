from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.maximize_window() # Browser ko bada karne ke liye taake saare buttons nazar aayein
driver.get("https://demoqa.com/alerts")
time.sleep(2)

driver.find_element(By.ID, "alertButton").click()
alert = driver.switch_to.alert
print("Simple Alert text:", alert.text)
alert.accept()
time.sleep(1)

confirm_btn = driver.find_element(By.ID, "confirmButton")
driver.execute_script("arguments[0].scrollIntoView(true);", confirm_btn) # Scroll down
confirm_btn.click()
alert = driver.switch_to.alert
print("Confirm Alert text:", alert.text)
alert.accept()
time.sleep(1)
