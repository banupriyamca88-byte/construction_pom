from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class HomePage(BasePage):

    SERVICES = (By.LINK_TEXT, "Services")
    PROJECTS = (By.LINK_TEXT, "Projects")
    CONTACT = (By.LINK_TEXT, "Contact")
    FREE_CONSULT = (By.XPATH, "//a[contains(., 'Free Consultation')]")

    def go_to_services(self):
        self.click(self.SERVICES)

    def go_to_projects(self):
        self.click(self.PROJECTS)

    def go_to_contact(self):
        self.click(self.CONTACT)

    def open_consultation(self):
        self.click(self.FREE_CONSULT)
