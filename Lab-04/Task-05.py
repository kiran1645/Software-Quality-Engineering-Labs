from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://demoqa.com/alerts")
time.sleep(2)


prompt_btn = driver.find_element(By.ID, "promtButton")
driver.execute_script("arguments[0].scrollIntoView(true);", prompt_btn)
time.sleep(1)
prompt_btn.click()

alert = driver.switch_to.alert
alert.send_keys("Kiran")
alert.accept()

result = driver.find_element(By.ID, "promptResult").text
print("Prompt result text:", result)

time.sleep(2)
driver.quit()
