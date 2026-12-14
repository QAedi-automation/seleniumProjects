from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC    
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver



class GeneralPage:

    def __init__(self, driver: WebDriver, timeout: int = 10):
        self._driver = driver
        self._wait = WebDriver(driver, timeout)

        
