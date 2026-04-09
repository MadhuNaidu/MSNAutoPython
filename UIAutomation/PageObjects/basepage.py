"""
POM: Page object model, here we can write reusable componets and we write web locators into a separate classes

"""
from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.driver.get("https://automationexercise.com/")
        self.driver.maximize_window()
        self.driver.implicitly_wait(30)

    def find(self, locator):
        try:
            return WebDriverWait(self.driver, 30).until(
                EC.visibility_of_element_located(locator)
            )

        except NoSuchElementException as e:
            print("No such element:", e)

    def finds(self, locator):
        try:
            return WebDriverWait(self.driver, 30).until(
                EC.visibility_of_all_elements_located(locator))

        except Exception as e:
            return []

    def click(self, locator):
        self.find(locator).click()

    def text(self, locator):
        return self.find(locator).text

    def send_keys(self, locator, value):
        self.find(locator).send_keys(value)

    def select_dropdown(self, locator, value=None, text=None, index=None):
        """
        selecting the dropdown options by using select class
        :param locator:
        :param value:
        :param text:
        :param index:
        :return:
        """
        sel = self.find(locator)
        if value:
            sel.select_by_value(value)
        elif text:
            sel.select_by_visible_text(text)
        elif index:
            sel.select_by_index(index)
        else:
            print("Invalid select option")

    def select_checkbox(self, locator):
        try:
            if not self.find(locator).is_selected():
                self.find(locator).click()
            else:
                print("Already selected")
        except NoSuchElementException as e:
            print("Got the exception")


