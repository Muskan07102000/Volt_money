import pytest
from selenium import webdriver
from pages.eligibility_page import EligibilityPage
import time

@pytest.fixture
def setup():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()

def test_invalid_pan_submission(setup):
    page = EligibilityPage(setup)
    page.load_page()
    page.enter_pan("12345")
    page.check_consent()
    page.submit_form()
    time.sleep(3)
    assert "invalid" in setup.page_source.lower() or "error" in setup.page_source.lower()
