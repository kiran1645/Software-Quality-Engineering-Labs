from selenium import webdriver
import time
# Start chrome browser
driver = webdriver.Chrome()
# Open three web pages one by one
driver.get("https://www.manthira.store")
time.sleep(2)
driver.get("https://www.youtube.com")
time.sleep(2)
driver.get("https://www.limelight.pk")
time.sleep(2)
# Go back two times
driver.back()
driver.back()
# Print title after going back
print("Title after back twice:", driver.title)
time.sleep(2)
# Go forward one time
driver.forward()
# Print title after going forward
print("Title after forward once:", driver.title)
time.sleep(2)
# Quit the browser
driver.quit()
