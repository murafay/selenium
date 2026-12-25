"""
Action Chains & Alerts in Selenium
----------------------------------
ActionChains  -> mouse movements: hover, right-click, drag & drop, double-click.
Alerts        -> JavaScript pop-ups: accept, dismiss, read text, type into prompt.
"""

import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from webdriver_manager.chrome import ChromeDriverManager

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.maximize_window()

# ---------------- ACTION CHAINS (hover) ----------------
driver.get("https://www.saucedemo.com/")
driver.find_element(By.ID, "user-name").send_keys("standard_user")
driver.find_element(By.ID, "password").send_keys("secret_sauce")
driver.find_element(By.ID, "login-button").click()
time.sleep(2)

actions = ActionChains(driver)
first_product = driver.find_element(By.CLASS_NAME, "inventory_item_name")

# Move the mouse to (hover over) the first product
actions.move_to_element(first_product).perform()
print("Hovered over:", first_product.text)
time.sleep(2)

# Double click / right click examples (syntax):
# actions.double_click(element).perform()
# actions.context_click(element).perform()
# actions.drag_and_drop(source, target).perform()

# ---------------- ALERTS ----------------
# Demo page with JS alert/confirm/prompt buttons
driver.get("https://the-internet.herokuapp.com/javascript_alerts")
time.sleep(1)

# Simple alert -> accept it
driver.find_element(By.XPATH, "//button[text()='Click for JS Alert']").click()
alert = driver.switch_to.alert
print("Alert text:", alert.text)
alert.accept()
time.sleep(1)

# Confirm box -> dismiss it (click Cancel)
driver.find_element(By.XPATH, "//button[text()='Click for JS Confirm']").click()
confirm = driver.switch_to.alert
confirm.dismiss()
time.sleep(1)

# Prompt box -> type text then accept
driver.find_element(By.XPATH, "//button[text()='Click for JS Prompt']").click()
prompt = driver.switch_to.alert
prompt.send_keys("Hello from Selenium")
prompt.accept()
time.sleep(1)

driver.quit()
