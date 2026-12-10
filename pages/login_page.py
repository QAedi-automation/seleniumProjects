from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selctors.login_selectors import LoginSelectors





class Login:

    #Constructor
    def __init__(self, driver: WebDriver, timeout: int = 10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)
        self._username: str = LoginSelectors.username
        self._passwrod: str = LoginSelectors.password
        self._button : str = LoginSelectors.button
        self._message : str = LoginSelectors.message  


    #Type username
    def typeUserName(self, username: str) -> None:
        el = self.wait.until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, self._username))
        )
        el.clear()
        el.send_keys(username)

    #Type password
    def typePassword(self, password: str) -> None:
        el = self.wait.until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, self._passwrod))
        )      
        el.clear()
        el.send_keys(password)

    #Click login button
    def clickButton(self) -> None:
        el = self.wait.until(
            EC.element_to_be_clickable((
                By.NAME, self._button
            ))
        )      
        el.click()

    #Returns the element's text 
    def getText(self) -> str:
        el = self.wait.until(
            EC.visibility_of_element_located((By.XPATH, self._message))
        )
        return el.text    




            