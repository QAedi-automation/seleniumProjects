import pytest
from pages.page_test import GeneralPage



#1 --> It verifies that element exits in DOM

@pytest.mark.hidden_element
def test_none_display_lement(firefox):
    driver = GeneralPage(firefox)
    el = driver.element_with_none_dispaly()
    assert el.is_displayed() is False