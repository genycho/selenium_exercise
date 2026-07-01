from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.user_pages import LoginPage
from pages.product_pages import ProductsPage
from pages.product_pages import CartPage
import test_data

def test_basicflow_0101(get_target_url, get_driver):
    """ 테스트 설명 : 로그인 (POM 사용하지 않음)"""
    driver = get_driver
    driver.get(get_target_url)
    wait = WebDriverWait(driver, 10)
    login_page = LoginPage(driver)

    # 최초 진입
    wait.until(EC.presence_of_element_located(LoginPage.CENTER_TEXT))
    assert "Swag Labs" == driver.find_element(*LoginPage.CENTER_TEXT).text

    # 1.아이디, 비밀번호 입력 후 로그인
    login_page.login(test_data.USER_ID1, test_data.USER_PW)
    # driver.find_element(*LoginPage.USER_ID).send_keys(test_data.USER_ID1)
    # driver.find_element(*LoginPage.PASSWORD).send_keys(test_data.USER_PW)
    # driver.find_element(*LoginPage.LOGIN_BUTTON).click()

    # 2. 로그인 성공, Products 페이지 여부 확인
    wait.until(EC.visibility_of_element_located(ProductsPage.PRODUCT_TITLE))
    assert "Products" == driver.find_element(*ProductsPage.PRODUCT_TITLE).text

    # 3. 첫번째 아이템 확인 후 장바구니에 추가
    assert "Sauce Labs Backpack" == driver.find_element(*ProductsPage.FIRST_ITEM_TITLE).text
    driver.find_element(*ProductsPage.ADD_TO_CART_BUTTON).click()
    wait.until(EC.element_to_be_clickable(ProductsPage.REMOVE_BUTTON))
    assert "Remove" == driver.find_element(*ProductsPage.REMOVE_BUTTON).text

    # 4. 장바구니 페이지로 이동
    driver.find_element(*ProductsPage.CART_ICON).click()

    # 5. 장바구니 페이지 확인
    wait.until(EC.visibility_of_element_located(CartPage.CART_PAGE_TITLE))
    assert "Your Cart" == driver.find_element(*CartPage.CART_PAGE_TITLE).text
    wait.until(EC.visibility_of_element_located(CartPage.CART_FIRST_ITEM_TITLE))
    assert "Sauce Labs Backpack" == driver.find_element(*CartPage.CART_FIRST_ITEM_TITLE).text
    
    # 6. 아이템 삭제 후 다시 Products 페이지로 돌아가기
    driver.find_element(*CartPage.CART_ITEM_REMOVE_BUTTON_ID).click()
    driver.implicitly_wait(3)
    driver.find_element(*CartPage.CONTINUE_SHOPPING_BUTTON_ID).click()

    # 7. Products 페이지 확인 후 로그아웃 
    wait.until(EC.visibility_of_element_located(ProductsPage.PRODUCT_TITLE))
    assert "Products" == driver.find_element(*ProductsPage.PRODUCT_TITLE).text
    # 왼쪽 햄버거 클릭후 로그아웃
    wait.until(EC.element_to_be_clickable(ProductsPage.MENU_BUTTON_ID))
    driver.find_element(*ProductsPage.MENU_BUTTON_ID).click()
    wait.until(EC.element_to_be_clickable(ProductsPage.LOGOUT_BUTTON_ID))
    driver.find_element(*ProductsPage.LOGOUT_BUTTON_ID).click()

    # 8.로그인 페이지 확인.
    wait.until(EC.visibility_of_element_located(LoginPage.CENTER_TEXT))
    assert "Swag Labs" == driver.find_element(*LoginPage.CENTER_TEXT).text
   