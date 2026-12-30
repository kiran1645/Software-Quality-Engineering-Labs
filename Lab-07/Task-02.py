import time
from selenium import webdriver
from selenium.webdriver.common.by import By

opts = webdriver.ChromeOptions()
opts.page_load_strategy = "eager"
opts.add_argument("--disable-gpu")
opts.add_argument("--disable-dev-shm-usage")
opts.add_experimental_option("excludeSwitches", ["enable-logging"])

driver = webdriver.Chrome(options=opts)
driver.maximize_window()
driver.get("https://demoqa.com/automation-practice-form")
time.sleep(2)

phone = driver.find_element(By.ID, "userNumber")
driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", phone)

phone.clear()
phone.send_keys("0300123456")
print("Numeric value:", repr(phone.get_attribute("value")))

phone.clear()
phone.send_keys("abcdefghij")
val = phone.get_attribute("value")
print("Alpha value:", repr(val))
print("Only digits?:", val.isdigit())

submit = driver.find_element(By.ID, "submit")
driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", submit)
driver.execute_script("arguments[0].click();", submit)
time.sleep(1)
print("Border:", phone.value_of_css_property("border-color"))

driver.quit()