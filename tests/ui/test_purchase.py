from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.checkout_page import CheckoutPage

def test_full_purchase_flow(driver):
    driver.get("https://www.saucedemo.com/")
    
    # Login
    LoginPage(driver).login("standard_user", "secret_sauce")
    
    # Selección y Carrito
    inv = InventoryPage(driver)
    inv.add_backpack_to_cart()
    inv.go_to_cart()
    
    # Checkout
    chk = CheckoutPage(driver)
    chk.click_checkout() 
    chk.fill_checkout_info("Julian", "Salazar", "12345")
    chk.finish_purchase()
    
    assert "checkout-complete.html" in driver.current_url