from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from datetime import datetime

print("Run Date & Time:", datetime.now())

driver = webdriver.Chrome()
driver.get("https://www.google.com")

wait = WebDriverWait(driver, 10)


search = wait.until(EC.presence_of_element_located((By.NAME, "q")))
search.send_keys("Selenium Automation")
search.send_keys(Keys.RETURN)


wait.until(EC.url_contains("search"))


print("Page Title:", driver.title)
print("Current URL:", driver.current_url)

driver.quit()
