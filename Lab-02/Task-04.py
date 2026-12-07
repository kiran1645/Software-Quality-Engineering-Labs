from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://github.com/login")
time.sleep(2)

# Username field ko alag-alag tareeqon se dhoondna
driver.find_element(By.ID, 'login_field')
print("Found by ID!")

driver.find_element(By.NAME, 'login')
print("Found by Name!")

driver.find_element(By.CSS_SELECTOR, 'input#login_field')
print("Found by CSS Selector!")

driver.quit()
