"""
Dropdowns in Selenium
---------------------
A normal <select> dropdown is handled with the special `Select` class.
We can select an option by visible text, by value, or by index.
"""

import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from webdriver_manager.chrome import ChromeDriverManager

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://www.saucedemo.com/")
driver.maximize_window()

# Log in first
driver.find_element(By.ID, "user-name").send_keys("standard_user")
driver.find_element(By.ID, "password").send_keys("secret_sauce")
driver.find_element(By.ID, "login-button").click()
time.sleep(2)

# The "Sort" dropdown on the products page
sort_dropdown = Select(driver.find_element(By.CLASS_NAME, "product_sort_container"))

# 1. Select by visible text
sort_dropdown.select_by_visible_text("Price (low to high)")
time.sleep(2)

# 2. Select by value
sort_dropdown.select_by_value("za")        # Name (Z to A)
time.sleep(2)

# 3. Select by index (0-based)
sort_dropdown.select_by_index(0)           # back to the first option
time.sleep(2)

# Print all available options
print("Available options:")
for option in sort_dropdown.options:
    print(" -", option.text)

driver.quit()
