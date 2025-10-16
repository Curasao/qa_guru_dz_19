from appium.webdriver.common.appiumby import AppiumBy
from selene import browser, have
import time

def test_search_android(mobile_management_android):
    browser.element((AppiumBy.ACCESSIBILITY_ID, "Search Wikipedia")).click()
    time.sleep(15)
    browser.element((AppiumBy.ID, "org.wikipedia.alpha:id/search_src_text")).type('Appium')
    time.sleep(15)
    results = browser.all((AppiumBy.ID, "org.wikipedia.alpha:id/page_list_item_title"))
    time.sleep(15)
    results.should(have.size_greater_than(0))
    time.sleep(15)
    results.first.should(have.text('Appium'))


def test_open_article(mobile_management_android):
    browser.element((AppiumBy.ACCESSIBILITY_ID, "Search Wikipedia")).click()
    time.sleep(15)
    browser.element((AppiumBy.ID, "org.wikipedia.alpha:id/search_src_text")).type('Python')
    time.sleep(15)
    results = browser.all((AppiumBy.ID, "org.wikipedia.alpha:id/page_list_item_title"))
    time.sleep(15)
    results.first.should(have.text('Python'))
    time.sleep(15)
    results.first.click()
