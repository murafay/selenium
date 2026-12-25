"""
Locators in Selenium
--------------------
Selenium gives us 8 ways to find a web element on a page.
This example opens saucedemo.com and shows each locator strategy.
"""

import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://www.saucedemo.com/")
driver.maximize_window()
time.sleep(2)

# 1. By ID
driver.find_element(By.ID, "user-name").send_keys("standard_user")

# 2. By NAME
driver.find_element(By.NAME, "password").send_keys("secret_sauce")

# 3. By CLASS_NAME  (just reading it, not clicking)
login_btn_by_class = driver.find_element(By.CLASS_NAME, "submit-button")

# 4. By TAG_NAME
page_input = driver.find_element(By.TAG_NAME, "input")

# 5. By CSS_SELECTOR
login_btn_css = driver.find_element(By.CSS_SELECTOR, "input#login-button")

# 6. By XPATH
login_btn_xpath = driver.find_element(By.XPATH, "//input[@id='login-button']")

# 7 & 8. LINK_TEXT / PARTIAL_LINK_TEXT are used for <a> links, e.g.:
#   driver.find_element(By.LINK_TEXT, "Sign in")
#   driver.find_element(By.PARTIAL_LINK_TEXT, "Sign")

# Click login using the CSS locator
login_btn_css.click()
time.sleep(3)

print("Current URL after login:", driver.current_url)
driver.quit()
