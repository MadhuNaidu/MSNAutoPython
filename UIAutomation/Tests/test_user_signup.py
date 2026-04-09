"""
pytest: it is open source framework for automation testing
testcase filename, testcase class name and testcase name must be starts with test
 then only pytest will recognize pytest testcases

cmd opts: -s : to display the logs in console
-v : verbose
-k : to collect the testcases we can use k with testcase name
-m : to collect the testcases we can use m marker name


"""
import time

from selenium.common import NoSuchElementException
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.ui import WebDriverWait
"""

Exceptions:
    WebDriverException:
    NoSuchElementException:
    ElementClickInterceptedException:
    TimeoutException:

"""
import pytest

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as ec


class TestUserSignup:

    def test_user_registration(self):
        driver = webdriver.Chrome()
        driver.get("https://automationexercise.com/")
        driver.implicitly_wait(30)
        wait = WebDriverWait(driver, 30, 5, ignored_exceptions=[NoSuchElementException])
        status = driver.find_element(By.CSS_SELECTOR, 'li>a[href="/"]').is_displayed()
        # assert we can use to compare and do the verification
        print("home status:", status)
        assert status is True
        driver.find_element(By.CSS_SELECTOR, '[href="/login"]').click()
        assert driver.find_element(By.CSS_SELECTOR, '[class="signup-form"] h2').is_displayed(), \
                "signup form is not displayed"
        driver.find_element(By.CSS_SELECTOR, '[data-qa="signup-name"]').send_keys("sdkjskf")
        driver.find_element(By.CSS_SELECTOR, '[data-qa="signup-email"]').send_keys("sdkjskf@gmail.com")
        time.sleep(10)
        driver.find_element(By.CSS_SELECTOR, '[data-qa="signup-button"]').click()

        # select_day = Select(driver.find_element(By.CSS_SELECTOR, '[id="days"]'))
        """
        select_by_value:
        select_by_index:
        select_by_visible_text:
        """
        # select_day.select_by_index(3)
        # select_day.select_by_value("6")
        # # select_day.select_by_visible_text("8")
        #
        # print(driver.find_element(By.CSS_SELECTOR, '[id="newsletter"]').is_selected())
        # print(driver.find_element(By.CSS_SELECTOR, '[id="optin"]').is_selected())
        #
        driver.find_element(By.CSS_SELECTOR, '[id="newsletter"]').click()
        driver.find_element(By.CSS_SELECTOR, '[id="optin"]').click()
        #
        # print(driver.find_element(By.CSS_SELECTOR, '[id="newsletter"]').is_selected())
        # print(driver.find_element(By.CSS_SELECTOR, '[id="optin"]').is_selected())
        print("******** explicitly_wait ***************")
        print(driver.title)
        wait.until(ec.title_is(driver.title))
        ele = driver.find_element(By.ID, 'optin')
        wait.until(ec.element_to_be_selected(ele))
        print("******** explicitly_wait ***************")
        """
        Waits:
        implicitly_wait: it is a global wait, 
        once we set this can be applicable for all the locators for the session
        explicitly_wait:This can work based on the expected condition
        fluent_wait:
        """