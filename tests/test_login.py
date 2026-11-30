
import os
import pytest

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

from pages.login_page import LoginPage


@pytest.fixture
def driver():

    options = Options()

    # Headless mode for Jenkins
    if os.getenv("CI") == "true":
        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--window-size=1920,1080")

    browser = webdriver.Chrome(options=options)

    yield browser

    browser.quit()


def test_valid_login(driver):

    # Read credentials from environment variables
    employee_id = os.getenv("PAI_EMPLOYEE_ID")
    password = os.getenv("PAI_PASSWORD")

    assert employee_id, "PAI_EMPLOYEE_ID is not configured"
    assert password, "PAI_PASSWORD is not configured"

    # Open PAI ERP
    driver.get("https://pai-erp-qa.pineappleai.cloud/Login")

    print("\nPAI ERP login page opened")

    # Perform login
    login_page = LoginPage(driver)
    login_page.login(employee_id, password)

    print("Login button clicked")

    # Wait for login response
    WebDriverWait(driver, 20).until(
        lambda browser: browser.current_url.rstrip("/").lower()
        != "https://pai-erp-qa.pineappleai.cloud/login"
    )

    print("Current URL:", driver.current_url)
    print("Page Title:", driver.title)

    # Verify navigation away from login page
    assert "/login" not in driver.current_url.lower(), (
        "Login failed: still on login page"
    )

    print("PAI ERP login successful!")
