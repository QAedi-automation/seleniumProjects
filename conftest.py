from selenium import webdriver
from selenium.webdriver.firefox.options import Options
import pytest
from pathlib import Path

file_path = Path(__file__).parent / "src" / "dynamic_ids_login.html"




opt = Options()
opt.add_argument("-private")

@pytest.fixture
def firefox():
    driver = webdriver.Firefox(options=opt)
    driver.get(file_path.resolve().as_uri())
    yield driver
    driver.close()

