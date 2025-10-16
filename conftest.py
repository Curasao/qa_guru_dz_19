import pytest
import allure
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.options.ios import XCUITestOptions
from selene import browser
from settings import config
from utils import attach


def start_driver(options, platform_name: str):
    """Создаёт драйвер Appium и подключает его к selene.browser"""

    driver = webdriver.Remote(
        command_executor=config.remote_url or "http://hub.browserstack.com/wd/hub",
        options=options
    )
    browser.config.timeout = 20
    browser.config.driver = driver

    print(f"DEBUG: {platform_name} driver created")
    return driver


def stop_driver(driver, platform_name: str):
    """Завершает драйвер + делает аттачи в allure"""

    session_id = getattr(driver, "session_id", None)
    print(f"DEBUG: tearing down {platform_name} session_id={session_id}")

    with allure.step(f"Tear down {platform_name} app session"):
        try:
            driver.quit()
        except Exception as e:
            print(f"WARNING: driver.quit() raised: {e}")

    try:
        if session_id:
            attach.attach_bstack_video(session_id)
    except Exception as e:
        print(f"WARNING: attach_bstack_video failed: {e}")

    print(f"=== END {platform_name} session ===")


@pytest.fixture
def mobile_management_android():
    options = UiAutomator2Options().load_capabilities({
        "platformName": "Android",
        "platformVersion": "13.0",
        "deviceName": "Samsung Galaxy S23",
        "automationName": "UiAutomator2",
        "app": "bs://sample.app",
        "bstack:options": {
            "projectName": "First Python project",
            "buildName": "browserstack-build-1",
            "sessionName": "Android test session",
            "userName": config.user_name,
            "accessKey": config.access_key,
        }
    })

    driver = start_driver(options, "Android")
    yield driver
    stop_driver(driver, "Android")


@pytest.fixture
def mobile_management_ios():
    options = XCUITestOptions().load_capabilities({
        "platformName": "iOS",
        "platformVersion": "",   # укажи нужную версию iOS
        "deviceName": "iPhone 15",
        "automationName": "XCUITest",
        "app": "bs://sample.app",
        "bstack:options": {
            "projectName": "First Python project",
            "buildName": "browserstack-build-1",
            "sessionName": "iOS test session",
            "userName": config.user_name,
            "accessKey": config.access_key,
        }
    })

    driver = start_driver(options, "iOS")
    yield driver
    stop_driver(driver, "iOS")