from appium.webdriver.common.appiumby import AppiumBy
from selene import browser, have, be
import time


def test_search_ios(mobile_management_ios):
    browser.element((AppiumBy.ACCESSIBILITY_ID, "Text Button")).click()
    time.sleep(15)
    browser.element((AppiumBy.ACCESSIBILITY_ID, "Text Input")).type("hello@browserstack.com" + "\n")
    time.sleep(15)
    text_output = browser.element((AppiumBy.ACCESSIBILITY_ID, "Text Output")).should(be.clickable)
    time.sleep(15)
    text_output.should(have.text("hello@browserstack.com"))
