"""
in pytest testcase filename, testcase class name and test method / defination
must be start with test

to collect testcases we can use testcase name or testcase marker name
pytest-xdist: by using it we can acheive parallel execution
pytest-html: by using it we can generate test reports in html format


"""
import time

import pytest
from selenium.webdriver.common.alert import Alert
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from UIAutomation.PageObjects.userpage import UserPage


class TestUserRegister:

    @pytest.mark.regression
    @pytest.mark.order(1)
    def test_user_register(self, open_browser):
        user = UserPage(driver=open_browser)
        user.signup_with_username_email("msn", "msn123@gmail.com")

    @pytest.mark.regression
    @pytest.mark.order(2)
    @pytest.mark.dependency(name='test_user_register')
    @pytest.mark.smoke
    @pytest.mark.skip(reason="test is invalid")
    @pytest.mark.skipif(browser='firefox')
    @pytest.mark.parametrize('username, password', [('msn@gmail.com', 'msn123'), ('msn@gmail.com', 'msn123')])
    def test_login_with_username_password(self, open_browser, username, password):
        user = UserPage(driver=open_browser)
        user.login_with_username_password(username=username, password=password)

    @pytest.mark.regression
    @pytest.mark.sanity
    @pytest.mark.parametrize('username, password', [('msn@gmail.com', 'msn123'), ('m@gmail.com', 'msn123')])
    def test_login_with_invalid_username_password(self, open_browser, username, password):
        user = UserPage(driver=open_browser)
        msg = user.login_with_invalid_username_password(username=username, password=password)
        assert msg == 'Your email or password is incorrect!', 'test invalid login text mismatching'

    @pytest.mark.screenshot
    def test_screenshot(self, open_browser):
        driver = open_browser
        userpage = UserPage(driver)
        time.sleep(5)
        print(dir(driver))
        # driver.save_screenshot('Output/Screenshots/file1.png')
        # driver.get_screenshot_as_file('Output/Screenshots/file1.png')
        # driver.get_screenshot_as_jpg()

    @pytest.mark.window_handles
    def test_window_handles(self, open_browser):
        driver = open_browser
        driver.get('https://www.amazon.in/')
        driver.find_element(By.XPATH, "//span[contains(text(), 'Air conditioners')]").click()

        driver.find_element(By.CSS_SELECTOR, '[cel_widget_id="MAIN-SEARCH_RESULTS-2"]').click()
        handles = driver.window_handles
        current_window = driver.current_window_handle
        current_title = driver.title # Amazon.in
        driver.switch_to.window(handles[1])

    @pytest.mark.alert
    def test_alerts(self, open_browser):
        """
                web based alerts: we can handle by using selenium
                window based alerts: we cannot handle window based popup / alerts
                """
        driver = open_browser
        user = UserPage(driver)
        driver.get("https://demoqa.com/alerts")
        """
        user.click(user.see_alert)
        time.sleep(5)
        alert = Alert(driver)
        print("alert text:", alert.text)
        alert.accept()
        """
        """
        user.click(user.timed_alert)
        wait = WebDriverWait(driver, 30, 5)
        wait.until(expected_conditions.alert_is_present())
        time.sleep(3)
        alert = Alert(driver)
        print("alert text:", alert.text)
        time.sleep(5)
        alert.accept()
        """
        user.click(user.prompt_btn_alert)
        wait = WebDriverWait(driver, 30, 5)
        wait.until(expected_conditions.alert_is_present())
        alert = Alert(driver)
        print("alert text:", alert.text)
        alert.send_keys("hello")
        time.sleep(5)
        alert.accept()
        time.sleep(30)

    @pytest.mark.iframe
    def test_frames(self, open_browser):
        driver = open_browser
        driver.get("https://www.w3schools.com/html/html_iframe.asp")
        # frame_ele = driver.find_element(By.TAG_NAME, 'iframe')
        frame_ele = driver.find_element(By.XPATH, '//iframe[@title="W3Schools HTML Tutorial"]')
        driver.switch_to.frame(frame_ele)

        print("ele:", driver.find_element(By.XPATH, '//h2[contains(text(), "Learn HTML")]').is_displayed())
        print("ele text:", driver.find_element(By.XPATH, '//h2[contains(text(), "Learn HTML")]').text)
        time.sleep(10)
        driver.switch_to.default_content() # it will switch to main page

