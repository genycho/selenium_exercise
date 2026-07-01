from pages.base_page import BasePage
from selenium.webdriver.common.by import By

class CartPage(BasePage):
    CART_PAGE_TITLE = (By.XPATH, "//div[@id='header_container']/div[2]/span") #Your Cart
    CART_FIRST_ITEM_TITLE = (By.XPATH, "//a[@id='item_4_title_link']/div") #Sauce Labs Backpack
    CONTINUE_SHOPPING_BUTTON_ID = (By.ID, "continue-shopping") #쇼핑으로 돌아가기 이동
    CART_ITEM_REMOVE_BUTTON_ID = (By.ID, "remove-sauce-labs-backpack") # Remove

    def __init__(self, driver):
        super().__init__(driver)


class ProductsPage(BasePage):
    CART_ICON = (By.XPATH, "//div[@id='shopping_cart_container']/a")
    PRODUCT_TITLE = (By.XPATH, "//div[@id='header_container']/div[2]/span")   #Products
    FIRST_ITEM_TITLE = (By.XPATH, "//a[@id='item_4_title_link']/div")   #Sauce Labs Backpack
    ADD_TO_CART_BUTTON = (By.ID, "add-to-cart-sauce-labs-backpack")#Add to cart
    REMOVE_BUTTON = (By.ID, "remove-sauce-labs-backpack")#Remove
    # 왼쪽 햄버거 클릭후 로그아웃
    MENU_BUTTON_ID = (By.ID, "react-burger-menu-btn")
    LOGOUT_BUTTON_ID = (By.ID, "logout_sidebar_link")

    def __init__(self, driver):
        super().__init__(driver)

    def is_cart_icon_displayed(self):
        return self.find_element(self.CART_ICON).is_displayed()