"""
Waits in Selenium
-----------------
Pages load at different speeds. Instead of guessing with time.sleep(),
Selenium gives us waits that pause only until an element is ready.

- Implicit wait : set once, applies to every find_element call.
- Explicit wait : wait for a specific condition on a specific element.
"""

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

# ---- Implicit wait: wait up to 10s for ANY element to appear ----
driver.implicitly_wait(10)

driver.get("https://www.saucedemo.com/")
driver.maximize_window()

driver.find_element(By.ID, "user-name").send_keys("standard_user")
driver.find_element(By.ID, "password").send_keys("secret_sauce")

# ---- Explicit wait: wait until the login button is clickable ----
login_button = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.ID, "login-button"))
)
login_button.click()

# ---- Explicit wait: wait until the inventory page has loaded ----
WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.CLASS_NAME, "inventory_list"))
)
print("Inventory page loaded successfully!")

driver.quit()
