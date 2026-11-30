
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:

    # Login page locators
    EMPLOYEE_ID = (
        By.CSS_SELECTOR,
        'input[aria-label="Employee ID"]'
    )

    PASSWORD = (
        By.CSS_SELECTOR,
        'input[aria-label="Password"]'
    )

    LOGIN_BUTTON = (
        By.CSS_SELECTOR,
        'button.welcome-login-btn'
    )

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def enter_employee_id(self, employee_id):
        field = self.wait.until(
            EC.visibility_of_element_located(self.EMPLOYEE_ID)
        )
        field.clear()
        field.send_keys(employee_id)

    def enter_password(self, password):
        field = self.wait.until(
            EC.visibility_of_element_located(self.PASSWORD)
        )
        field.clear()
        field.send_keys(password)

    def click_login(self):
        button = self.wait.until(
            EC.element_to_be_clickable(self.LOGIN_BUTTON)
        )
        button.click()

    def login(self, employee_id, password):
        self.enter_employee_id(employee_id)
        self.enter_password(password)
        self.click_login()
