import time


from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get('https://practicetestautomation.com/practice-test-login/')
# driver.get('https://automationexercise.com/')
# driver.maximize_window()
# Browser commands
# locators
# print(dir(webdriver.Chrome))
# time.sleep(10)
# driver.close()
# print(type(driver))

"""
ID:
XPATH:
    absolute xpath: it will start with single '/' and it will start from html body
    ex: /html/body/div/div/section/section/div[1]/div[2]/input
    relative xpath: it will start with double '//' and we can take attributes and values from near by element
    ex: //button[@id="submit"]
    
CSS SELECTOR: [id="error"]
NAME:
CLASS NAME:
TAG NAME:
LINK Text:
Partial Link Text:
"""

"""
Exceptions:
    WebDriverException:
    NoSuchElementException:
    ElementClickInterceptedException:
    NoAlertPresentException:
    InvalidSelectorException:
"""

"""
find_element: it will return single web element even though if it matches multiple webelements,
if it not matching any web element it will throw NoSuchElementException
find_elements: it will return list of web elements, if no matching it will return empty list
send_keys: to enter the data into input field

xpath methods:
contains text: 
startswith:
endswith:
contains tag:
xpath axes: parent, sibling, child etc


"""

"""
web drivers:
1. chromedriver
2. gechodriver
3. 
"""


# driver.find_element(By.ID, "username").send_keys("msn")
# driver.find_element(By.ID, "password").send_keys("msn123")
# driver.find_element(By.XPATH, '//button[@id="submit"]').click()
# print(driver.find_element(By.CSS_SELECTOR, '[id="error"]').text)
# print(driver.current_url)
# driver.find_element(By.NAME, 'username').send_keys("msn")
# driver.find_element(By.NAME, 'password').send_keys("msn123")
# driver.find_element(By.CLASS_NAME, 'btn').click()
# print(driver.find_element(By.CLASS_NAME, 'show').text)
# print(driver.find_element(By.TAG_NAME, 'h2').text)
# print(driver.find_element(By.TAG_NAME, 'h5').text)
# h5 = driver.find_elements(By.TAG_NAME, 'h5')
# h4 = driver.find_elements(By.TAG_NAME, 'h4')
# print("h4:", h4)
# print(h5)
# for i in h5:
#     print(i.text)
#
# driver.find_element(By.TAG_NAME, 'h4')
# driver.find_element(By.LINK_TEXT, 'Practice Test Automation.').click()
# links = driver.find_element(By.PARTIAL_LINK_TEXT, 'PRACT')
# print(links)
# time.sleep(5)
driver.close()

