"""
pytest we can write fixtures in conftest.py
We can write setup and teardown actions in fixtures
Preconditions we can write in fixtures
fixtures scope: function, class, module and session. by default scope is function

"""

import pytest
from selenium import webdriver


# scopes: function, class, module, session
@pytest.fixture(scope='function')
def open_browser():
    # setup
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    # teardown
    driver.close()


# @pytest.fixture
# def logs_gen(open_browser):
#     print("logs")


