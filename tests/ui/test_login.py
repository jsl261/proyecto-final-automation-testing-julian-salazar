import pytest
from pages.login_page import LoginPage
from utils.file_reader import get_data

test_data = get_data("data/users.json")

@pytest.mark.parametrize("user_info", test_data)
def test_login_flow(driver, user_info):
    driver.get("https://www.saucedemo.com/")
    login_page = LoginPage(driver)
    
    login_page.login(user_info["username"], user_info["password"])
    
    if user_info["expected_result"] == "success":
        assert "inventory.html" in driver.current_url
    else:
        # Buscamos el elemento de error en la página
        error_element = driver.find_element(*login_page.error_msg)
        assert error_element.is_displayed()