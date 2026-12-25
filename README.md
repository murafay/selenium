# Automate the Browser with Selenium (Python)

Learning Selenium WebDriver with Python — from the basics up to waits, locators,
dropdowns, action chains and headless runs.

**What is Selenium?** Selenium with Python is used to carry out automated test
cases for browsers or web applications.

**What is WebDriver?** A web-automation framework that lets us execute tests
across various browsers (Chrome, Firefox, Edge).

---

## Setup

```bash
# 1. (optional) create a virtual environment
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate

# 2. install dependencies
pip install -r requirements.txt
```

> **Drivers:** With Selenium 4 + `webdriver-manager`, the correct browser driver
> is downloaded automatically — no manual ChromeDriver/GeckoDriver setup needed.

Run any example:

```bash
python locators_example.py
```

---

## Repository structure

### 📘 Notes
| File | Topic |
|------|-------|
| `python selenium [part-1]` | Getting started, installing drivers, launching browsers |
| `python selenium [part-2]` | Locators, waits, common interactions |
| `WebElements in selenium`  | HTML tags & web elements reference |

### 🧪 Examples
| File | What it shows |
|------|---------------|
| `demowebsite.py`             | Login flow on saucedemo.com |
| `alnafi_login_module.py`     | Login flow (form fields + XPATH button) |
| `gmail_module.py`            | Multi-step login navigation |
| `locators_example.py`        | All 8 locator strategies (ID, NAME, CSS, XPATH, …) |
| `waits_example.py`           | Implicit vs explicit waits (`WebDriverWait`) |
| `dropdown_select_example.py` | Handling `<select>` dropdowns with the `Select` class |
| `actions_alerts_example.py`  | Action chains (hover/drag) + handling JS alerts |
| `screenshot_headless_example.py` | Screenshots + running Chrome headless |

---

## Locator strategies quick reference

```python
from selenium.webdriver.common.by import By

driver.find_element(By.ID, "id")
driver.find_element(By.NAME, "name")
driver.find_element(By.CLASS_NAME, "class")
driver.find_element(By.TAG_NAME, "tag")
driver.find_element(By.LINK_TEXT, "full link text")
driver.find_element(By.PARTIAL_LINK_TEXT, "part of link")
driver.find_element(By.CSS_SELECTOR, "div.box > input#id")
driver.find_element(By.XPATH, "//input[@id='id']")
```

## Tip: prefer explicit waits over `time.sleep()`

```python
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

element = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.ID, "login-button"))
)
```

> ⚠️ Never commit real usernames/passwords. The example login scripts keep the
> credential fields empty on purpose — fill them locally and don't push them.
