from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.maximize_window()

try:
    driver.get("https://demoqa.com/dynamic-properties")
    wait = WebDriverWait(driver, 15)

    enable_btn = wait.until(EC.element_to_be_clickable((By.ID, "enableAfter")))
    driver.execute_script("arguments[0].scrollIntoView(true);", enable_btn)
    enable_btn.click()
    print("Interacted with enableAfter button:", enable_btn.text)

    visible_btn = wait.until(EC.element_to_be_clickable((By.ID, "visibleAfter")))
    driver.execute_script("arguments[0].scrollIntoView(true);", visible_btn)
    visible_btn.click()
    print("Interacted with visibleAfter button:", visible_btn.text)
finally:
    driver.quit()