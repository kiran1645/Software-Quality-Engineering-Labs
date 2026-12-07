from selenium import webdriver
import time
# Start chrome and maximize window
driver = webdriver.Chrome()
driver.maximize_window()
# Open first website
driver.get("https://www.manthira.store")
print("First site title:", driver.title)
print("First site url:", driver.current_url)
time.sleep(2)
# Open second website
driver.get("https://www.youtube.com")
print("Second site title:", driver.title)
print("Second site url:", driver.current_url)
time.sleep(2)
# Go back and print title
driver.back()
print("Title after going back:", driver.title)
time.sleep(2)
# Go forward and print title
driver.forward()
print("Title after going forward:", driver.title)
time.sleep(2)
# Refresh page and print title
driver.refresh()
print("Title after refresh:", driver.title)
time.sleep(2)
# Close browser
driver.quit()
