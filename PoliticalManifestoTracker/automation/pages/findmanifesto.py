from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class FindManifesto:

    def __init__(self, driver):
        self.driver = driver

    url = "http://127.0.0.1:8000/en/location_based"

    manifesto_list = (By.ID, "manifesto-list")

    def open_page(self):
        self.driver.get(self.url)

    def select_district(self, district_name):

        WebDriverWait(self.driver, 15).until(
            EC.presence_of_element_located((By.TAG_NAME, "svg"))
        )

        district = WebDriverWait(self.driver, 15).until(
            EC.presence_of_element_located(
                (By.XPATH, f"//svg//polygon[contains(@hx-get,'{district_name}')]")
            )
        )

        ActionChains(self.driver).move_to_element(district).click().perform()

    def get_manifesto(self):
        manifesto_element = WebDriverWait(self.driver, 15).until(
            EC.presence_of_element_located(self.manifesto_list)
        )
        return manifesto_element.text