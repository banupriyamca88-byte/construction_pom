from utils.driver_factory import DriverFactory
from pages.home_page import HomePage
from pages.consultation_page import ConsultationPage

def test_full_flow():
    driver = DriverFactory.get_driver()

    try:
        home = HomePage(driver)
        consult = ConsultationPage(driver)

        home.open("https://construction-ai-5at9.onrender.com/")

        home.go_to_services()
        home.go_to_projects()
        home.go_to_contact()
        home.open("https://construction-ai-5at9.onrender.com/")
        home.open_consultation()

        consult.fill_form("Chennai", "9876543210")
        consult.submit_form()

    finally:
        driver.quit()
