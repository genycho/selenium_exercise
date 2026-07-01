import os
from datetime import datetime
import pytest
from selenium import webdriver

SCREENSHOT_DIR = os.path.join(os.path.dirname(__file__), "..", "screenshots")

###### COMMON ######
def pytest_addoption(parser):
    parser.addoption("--target_url", action="store", default="https://www.saucedemo.com/", help="By default: https://www.saucedemo.com/")
    parser.addoption("--target_browser", action="store", default="chrome", help="By default: chrome")

@pytest.fixture(scope='session')
def get_target_url(pytestconfig):
   return pytestconfig.getoption("--target_url")

@pytest.fixture(scope='session')
def get_target_browser(pytestconfig):
   return pytestconfig.getoption("--target_browser")

@pytest.fixture(scope='module')
def get_driver(get_target_browser, request):
    if get_target_browser == "chrome":
        options = webdriver.ChromeOptions()
        # 자동화 실행 시 실 사용자의 프로필을 참조하지 않기 위해 게스트 모드 사용
        options.add_argument("--guest")
        # 비밀번호 유출 검사 및 크레덴셜(자격증명) 서비스 비활성화
        # options.add_argument("--disable-features=PasswordLeakDetection,SafeBrowsing,PasswordGeneration,AutofillAddressEnabled,AutofillCreditCardEnabled")
        driver = webdriver.Chrome(options=options)
        driver.implicitly_wait(10)
        driver.maximize_window()
        request.node.driver = driver
    else:
        raise ValueError(f"Unsupported browser: {get_target_browser}")
    yield driver
    driver.quit()

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """각 테스트 단계의 결과를 모니터링하는 pytest 훅 함수"""
    # 1. 테스트 실행 결과를 먼저 가져옵니다.
    outcome = yield
    report = outcome.get_result()
    
    # 2. 'call' 단계(실제 테스트 수행 단계)에서 실패했는지 확인합니다.
    if report.when == "call" and report.failed:
        driver = getattr(item, "driver", None)
        if driver:
            # 스크린샷 저장 폴더가 없으면 생성
            if not os.path.exists(SCREENSHOT_DIR):
                os.makedirs(SCREENSHOT_DIR)
                
            # 파일명 컨벤션: 테스트함수명_시간.png (파일명에 못 쓰는 특수문자 제거)
            clean_nodeid = item.name.replace("[", "_").replace("]", "_")
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            file_name = f"{clean_nodeid}_{timestamp}.png"
            file_path = os.path.join(SCREENSHOT_DIR, file_name)
            driver.save_screenshot(file_path)
            print(f"\n📸 테스트 실패! 스크린샷이 저장되었습니다: {file_path}")