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

def test_valid_pan_submission(setup):
    page = EligibilityPage(setup)
    page.load_page()
    page.enter_pan("ABCDE1234F")
    page.check_consent()
    page.submit_form()
    time.sleep(3)
    assert "thank-you" in setup.current_url.lower() or "eligibility" in setup.current_url.lower()
