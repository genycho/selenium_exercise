from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):
    """Locators for the login page elements
    """
    USER_ID=(By.ID, "user-name")
    PASSWORD=(By.ID, "password")
    LOGIN_BUTTON=(By.ID, "login-button")
    ERROR_MESSAGE=(By.XPATH, "//div[@id='login_button_container']/div/form/div[3]/h3")
    CENTER_TEXT=(By.XPATH, "//div[@class='login_logo']")

    def __init__(self, driver):
        super().__init__(driver)

    def login(self, username, password):
        """ Shared method to perform login action on the login page
        """
        self.enter_text(self.USER_ID, username)
        self.enter_text(self.PASSWORD, password)
        self.click(self.LOGIN_BUTTON)

