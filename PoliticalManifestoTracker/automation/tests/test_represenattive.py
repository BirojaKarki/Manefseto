from pages.findrepresentative import FindRepresentative
from selenium.webdriver.common.by import By
import csv
import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


def test_represntative(driver):
    page=FindRepresentative(driver)
    page.open_page()
    rep=page.findrepresentative()
    assert len(rep) > 0, "No representatives found"

def get_search_data():
    data=[]
    with open("automation/data/test_data_search.csv", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            data.append(row)
    return data
@pytest.mark.parametrize("test_data",get_search_data())
def test_search(driver,test_data):
    page=FindRepresentative(driver)
    page.open_page()
    page.searchrepresentative(test_data["search_name"])
    try:
        name = WebDriverWait(driver, 15).until(
            EC.presence_of_element_located(
                (By.XPATH, f"//*[contains(normalize-space(), '{test_data['search_name']}')]")
            )
        )
    except TimeoutException:
        pytest.fail(f"Representative '{test_data['search_name']}' not found in results")