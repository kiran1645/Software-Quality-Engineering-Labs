from selenium import webdriver

opts = webdriver.ChromeOptions()
opts.add_argument("--disable-gpu")
opts.add_argument("--disable-dev-shm-usage")
opts.add_experimental_option("excludeSwitches", ["enable-logging"])

html = """
<form onsubmit="err.textContent=(p1.value!==p2.value)?'Passwords do not match':'';return false;">
  <input id="p1" type="password">
  <input id="p2" type="password">
  <button id="go">Submit</button>
  <p id="err"></p>
</form>
"""

driver = webdriver.Chrome(options=opts)
driver.get("data:text/html;charset=utf-8," + html)

driver.find_element("id", "p1").send_keys("Test@1234")
driver.find_element("id", "p2").send_keys("Test@9999")
driver.find_element("id", "go").click()

print("Error:", driver.find_element("id", "err").text)
driver.quit()