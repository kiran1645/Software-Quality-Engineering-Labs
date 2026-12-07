import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver_imp = webdriver.Chrome()
try:
    driver_imp.implicitly_wait(10)
    driver_imp.get("https://demoqa.com/dynamic-properties")
    start_imp = time.time()
    el_imp = driver_imp.find_element(By.ID, "enableAfter")
    end_imp = time.time()
    print(f"Implicit Wait time to locate element: {end_imp - start_imp:.2f}s | Text: {el_imp.text}")
finally:
    driver_imp.quit()

driver_exp = webdriver.Chrome()
try:
    driver_exp.get("https://demoqa.com/dynamic-properties")
    wait = WebDriverWait(driver_exp, 15)
    start_exp = time.time()
    el_exp = wait.until(EC.element_to_be_clickable((By.ID, "enableAfter")))
    end_exp = time.time()
    print(f"Explicit Wait time to locate & verify clickable: {end_exp - start_exp:.2f}s | Text: {el_exp.text}")
finally:
    driver_exp.quit()