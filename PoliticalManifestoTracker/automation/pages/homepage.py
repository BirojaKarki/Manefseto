from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support import expected_conditions as EC

class Homepage:

    def __init__(self,driver):
        self.driver=driver

    url="http://127.0.0.1:8000/en/"

    def open_page(self):
        self.driver.get(self.url)

    def all_status(self):
        dropdown_element=self.driver.find_element(By.XPATH,"//select[@name='status']")
        dropdown = Select(dropdown_element)
        dropdown.select_by_value("Completed")
        manifesto_list = (By.ID, "manifesto-list")
        manifesto_element = WebDriverWait(self.driver, 15).until(
            EC.presence_of_element_located((By.ID, "manifesto-list"))
        )

        return manifesto_element.text


