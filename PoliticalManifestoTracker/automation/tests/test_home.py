from pages.homepage import Homepage
from selenium.webdriver.common.by import By

import pytest


def test_findmanifesto(driver):

    page=Homepage(driver)
    page.open_page()
    manfesto=page.all_status()
    assert len(manfesto)>0,"No manifesto found"