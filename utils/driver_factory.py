from selenium import webdriver
from selenium.webdriver.chrome.service import Service

class DriverFactory:
    @staticmethod
    def get_driver():
        service = Service()
        options = webdriver.ChromeOptions()
        options.add_argument("--start-maximized")
        return webdriver.Chrome(service=service, options=options)
