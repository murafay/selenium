"""
Screenshots & Headless mode in Selenium
---------------------------------------
Headless = run the browser without opening a visible window
           (useful for servers / CI pipelines).
Screenshot = save a .png image of the current page.
"""

import os
import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

# ---- configure headless Chrome ----
options = Options()
options.add_argument("--headless=new")      # run without a visible window
options.add_argument("--window-size=1920,1080")
options.add_argument("--no-sandbox")        # helpful inside containers/CI

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install()),
    options=options,
)

driver.get("https://www.saucedemo.com/")
time.sleep(2)

# ---- take a screenshot ----
os.makedirs("screenshots", exist_ok=True)
path = os.path.join("screenshots", "saucedemo_home.png")
driver.save_screenshot(path)

print("Page title :", driver.title)
print("Screenshot saved to:", path)

driver.quit()
