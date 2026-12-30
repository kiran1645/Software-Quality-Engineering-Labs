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

submit = driver.find_element(By.ID, "submit")
driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", submit)
driver.execute_script("arguments[0].click();", submit)
time.sleep(1)

for field_id in ["firstName", "lastName", "userNumber"]:
    el = driver.find_element(By.ID, field_id)
    print(
        field_id,
        "border:",
        el.value_of_css_property("border-color"),
        "| msg:",
        repr(el.get_attribute("validationMessage")),
    )

driver.quit()