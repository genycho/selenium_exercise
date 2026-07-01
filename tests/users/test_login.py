import test_data
from pages.user_pages import LoginPage
from pages.product_pages import ProductsPage

def test_login_success(get_target_url, get_driver):
    """ 테스트 설명 : 정상 로그인 """
    driver = get_driver
    driver.get(get_target_url)

    # 0.첫 페이지 표시 확인
    assert "Swag Labs" in driver.title

    # 1.아이디, 비밀번호 입력
    driver.find_element(*LoginPage.USER_ID).send_keys(test_data.USER_ID1)
    driver.find_element(*LoginPage.PASSWORD).send_keys(test_data.USER_PW)
    # 3.로그인 버튼 클릭
    driver.find_element(*LoginPage.LOGIN_BUTTON).click()

    # 4. 로그인 성공 여부 확인
    assert "Swag Labs" in driver.title
    cart_icon = driver.find_element(*ProductsPage.CART_ICON)
    assert cart_icon is not None
    assert True == cart_icon.is_displayed()
    # 5. 로그아웃


def test_login_fail(get_target_url, get_driver):
    """ 테스트 설명 : 로그인 """
    driver = get_driver
    driver.get(get_target_url)

    # 0.첫 페이지 표시 확인
    assert "Swag Labs" in driver.title

    # 1.아이디, 비밀번호 입력
    driver.find_element(*LoginPage.USER_ID).send_keys(test_data.USER_ID1)
    driver.find_element(*LoginPage.PASSWORD).send_keys("wrong_password")
    # 3.로그인 버튼 클릭
    driver.find_element(*LoginPage.LOGIN_BUTTON).click()

    # 4. 로그인 실패 메시지 확인
    error_message = driver.find_element(*LoginPage.ERROR_MESSAGE)
    assert error_message is not None
    assert error_message.is_displayed()
    assert "Epic sadface: Username and password do not match any user in this service" in error_message.text
    # 5. 로그아웃

