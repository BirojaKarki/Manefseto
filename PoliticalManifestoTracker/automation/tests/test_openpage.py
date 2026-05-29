from pages.openwebiste import Openwebsite
from selenium.webdriver.common.by import By
import pytest

def test_openwebsite(driver):
    driver.get("http://127.0.0.1:8000/en/")
    driver
    assert "en" in driver.current_url,"Failed opening website"
    print("Current url:",driver.current_url)
