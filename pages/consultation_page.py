from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from pages.base_page import BasePage

class ConsultationPage(BasePage):

    PROJECT_TYPE = (By.TAG_NAME, "select")
    LOCATION = (By.XPATH, "//input[contains(@placeholder,'Location')]")
    PHONE = (By.XPATH, "//input[contains(@type,'tel')]")
    SUBMIT = (By.XPATH, "//button[contains(., 'Book') or contains(., 'Submit')]")

    def fill_form(self, location, phone):
        # Select project type
        dropdown = self.get_element(self.PROJECT_TYPE)
        Select(dropdown).select_by_index(1)

        # Fill fields
        self.type(self.LOCATION, location)
        self.type(self.PHONE, phone)

    def submit_form(self):
        self.click(self.SUBMIT)
