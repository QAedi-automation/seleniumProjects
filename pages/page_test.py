from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC    
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from locators.general_selectors import GeneralSelectors



class GeneralPage:

    def __init__(self, driver: WebDriver, timeout: int = 10):
        self._driver = driver
        self._wait = WebDriverWait(driver, timeout)


    def element_with_none_dispaly(self):
        # Find the element
        el = self._wait.until(
            EC.presence_of_element_located((By.XPATH, GeneralSelectors.ELEMENT_DISPLAY_NONE ))
        )
        return el