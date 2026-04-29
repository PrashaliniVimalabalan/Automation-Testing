from selenium import webdriver
from login_page import LoginPage

def test_login_success():
    driver = webdriver.Chrome()
    driver.get("https://example.com/login")

    login_page = LoginPage(driver)
    login_page.login("testuser","password123")

    assert "Dashboard" in driver.title
    driver.quit()