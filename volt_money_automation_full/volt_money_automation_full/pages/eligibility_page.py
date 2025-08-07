from selenium.webdriver.common.by import By
import time

class EligibilityPage:
    def __init__(self, driver):
        self.driver = driver
        self.pan_input = (By.NAME, "pan")
        self.checkbox = (By.CLASS_NAME, "checkmark")
        self.submit_button = (By.XPATH, "//button[contains(text(),'Check Eligibility')]")

    def load_page(self):
        self.driver.get("https://voltmoney.in/check-loan-eligibility-against-mutual-funds")
        time.sleep(2)

    def enter_pan(self, pan_number):
        self.driver.find_element(*self.pan_input).send_keys(pan_number)

    def check_consent(self):
        self.driver.find_element(*self.checkbox).click()

    def submit_form(self):
        self.driver.find_element(*self.submit_button).click()
