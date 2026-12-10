import pytest
from pages.login_page import Login
from data.login_data import CREADENTIALS




@pytest.mark.smoke
@pytest.mark.parametrize(
        "username,password,expect", [
            (CREADENTIALS["username"], CREADENTIALS["password"], "Login successful!"),
            (CREADENTIALS["username"], "wrongPass", "Invalid username or password."),
        ]
)
def test_login(firefox, username, password, expect):
    driver = Login(firefox)
    driver.typeUserName(username)
    driver.typePassword(password)
    driver.clickButton()
    assert expect == driver.getText()
    
