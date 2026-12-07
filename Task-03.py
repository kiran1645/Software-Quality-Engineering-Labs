from selenium import webdriver
import time
# Initialize Chrome browser
driver = webdriver.Chrome()
# Open Manthira Store
driver.get("https://www.manthira.store")
print("Website 1 Title:", driver.title)
print("Website 1 URL:", driver.current_url)
time.sleep(2)
# Open YouTube
driver.get("https://www.youtube.com")
print("Website 2 Title:", driver.title)
print("Website 2 URL:", driver.current_url)
time.sleep(2)
# Open Limelight
driver.get("https://www.limelight.pk")
print("Website 3 Title:", driver.title)
print("Website 3 URL:", driver.current_url)
time.sleep(2)
# Go back twice to return to Manthira Store
driver.back()
driver.back()
print("Title after going back twice:", driver.title)
time.sleep(2)
# Go forward once to YouTube
driver.forward()
print("Title after going forward once:", driver.title)
time.sleep(2)

# Close the browser session
driver.quit()
