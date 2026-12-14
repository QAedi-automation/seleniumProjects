import pytest
from selenium import webdriver
from pathlib import Path

#Add options to browser
options = webdriver.FirefoxOptions()
options.add_argument('--private') # --> private mode
options.add_argument("--headless") # --> headless mode


#Find the UI sourc through a relative path
path = Path(__file__).parent / "src" / "index.html"



#A fixture to control browser >> Firefox
@pytest.fixture
def firefox():
    driver = webdriver.Firefox(options=options)
    driver.get(path.resolve().as_uri())
    yield driver
    driver.quit()