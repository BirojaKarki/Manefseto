from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class FindRepresentative:

    def __init__(self, driver):
        self.driver = driver

    url = "http://127.0.0.1:8000/en/representative/"

    def open_page(self):
        self.driver.get(self.url)

    def findrepresentative(self):
        rep_card = WebDriverWait(self.driver, 15).until(
            EC.presence_of_all_elements_located(
                (By.XPATH, "//body/main/div/div[2]/div[1]")
            )
        )

        return rep_card   # ← VERY IMPORTANT
    
    def searchrepresentative(self, search_element):
    # Find the search input
      search_box = self.driver.find_element(By.XPATH, "//input[@id='searchInput']")

    # Clear any existing text (good practice)
      search_box.clear()

    # Type the value from parameter
      search_box.send_keys(search_element)

    # No need to return anything