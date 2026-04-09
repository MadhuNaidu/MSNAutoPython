"""
This file contains userpage methods and locators
"""

from selenium.webdriver.common.by import By

from UIAutomation.PageObjects.basepage import BasePage


class UserPage(BasePage):
    """
    User page class have user registration page locators
    """
    def __init__(self, driver):
        super().__init__(driver=driver)
        self.driver.find_element(By.CSS_SELECTOR,  '[href="/login"]').click()
        # self.click(self.signup_icon)
    # Login
    # signup_icon = (By.CSS_SELECTOR,  '[href="/login"]')
    login_username = (By.CSS_SELECTOR, '[data-qa="login-email"]')
    login_password = (By.CSS_SELECTOR, '[data-qa="login-password"]')
    login_btn = (By.CSS_SELECTOR, '[data-qa="login-button"]')
    # error_msg = (By.XPATH, '//form//p')
    error_msg = (By.XPATH, '//form//p[contains(text(), "Your email or password is incorrect!")]')

    # Signup
    username = (By.CSS_SELECTOR, '[data-qa="signup-name"]')
    email = (By.CSS_SELECTOR, '[data-qa="signup-email')
    signup_btn = (By.CSS_SELECTOR, '[data-qa="signup-button')

    gender = (By.CSS_SELECTOR, '[id="id_gender1"]')
    password = (By.CSS_SELECTOR, '[data-qa="password"]')
    days_dropdown = (By.CSS_SELECTOR, '[id="days"]')
    months_dropdown = (By.CSS_SELECTOR, '[id="months"]')
    years_dropdown = (By.CSS_SELECTOR, '[id="years"]')

    news_letter_checkbox = (By.CSS_SELECTOR, '[id="newsletter"]')
    offers_checkbox = (By.XPATH, '//input[@id="optin"]')

    def signup_with_username_email(self, username, email):
        self.send_keys(self.username, username)
        self.send_keys(self.email, email)
        self.click(self.signup_btn)

    def enter_account_information(self, **kwargs):
        self.click(self.gender)
        self.send_keys(self.password, kwargs.get('password'))
        self.select_dropdown(self.days_dropdown, value="5")
        self.select_dropdown(self.months_dropdown, text="March")
        self.select_dropdown(self.years_dropdown, index=10)
        self.select_checkbox(self.news_letter_checkbox)
        self.select_checkbox(self.offers_checkbox)

    def login_with_username_password(self, username, password):
        self.send_keys(self.login_username, username)
        self.send_keys(self.login_password, password)
        self.click(self.login_btn)

    def login_with_invalid_username_password(self, username, password):
        self.send_keys(self.login_username, username)
        self.send_keys(self.login_password, password)
        self.click(self.login_btn)
        error_msg = self.find(self.error_msg).text
        return error_msg


    # https://demoqa.com/alerts alerts locators
    see_alert = (By.XPATH, '//button[@id="alertButton"]')
    timed_alert = (By.XPATH, '//button[@id="timerAlertButton"]')
    confirm_btn_alert = (By.XPATH, '//button[@id="confirmButton"]')
    prompt_btn_alert = (By.XPATH, '//button[@id="promtButton"]')

