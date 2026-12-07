from selenium import webdriver
import time
# Open chrome browser
driver = webdriver.Chrome()
# Open store website
driver.get("https://www.manthira.store")
time.sleep(2)
# Save title before refresh
old_title = driver.title
print("Before refresh title:", old_title)
# Refresh page
driver.refresh()
time.sleep(2)
# Save title after refresh
new_title = driver.title
print("After refresh title:", new_title)
# Check if both titles are same
if old_title == new_title:
    print("Result: Title is same after refresh")
else:
    print("Result: Title is changed")
# Close browser
driver.quit()
