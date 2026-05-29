from pages.findmanifesto import FindManifesto
from selenium.webdriver.common.by import By

import pytest


def test_findmanifesto(driver):

    page= FindManifesto(driver)
    page.open_page()
    page.select_district("Darchula")

    manfesto=page.get_manifesto()
    assert len(manfesto)>0,"No manifesto found"
    print("Manifestos for Darchula:\n", manfesto)

    