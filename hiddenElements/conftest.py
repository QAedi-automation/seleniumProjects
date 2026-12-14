import pytest
from selenium import webdriver




#A fixture to control browser >> Firefox
@pytest.fixture
def firefox():
    driver = webdriver.Firefox()
    yield driver
    driver.quit()