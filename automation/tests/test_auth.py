
from automation.pages.login_page import LoginPage


# TC-AUTH-001: Login with valid credentials
def test_login_with_valid_credentials(page):
    login_page = LoginPage(page)

    login_page.navigate()
    login_page.login("Admin", "admin123")

    login_page.verify_dashboard()


# TC-AUTH-002: Login with invalid credentials
def test_login_with_invalid_credentials(page):
    login_page = LoginPage(page)

    login_page.navigate()
    login_page.login("wrongUser", "wrongPassword")

    login_page.verify_error_message()


# TC-AUTH-003: Login with empty username
def test_login_with_empty_username(page):
    login_page = LoginPage(page)

    login_page.navigate()
    login_page.login("", "admin123")

    login_page.verify_required_message()


# TC-AUTH-004: Login with empty password
def test_login_with_empty_password(page):
    login_page = LoginPage(page)

    login_page.navigate()
    login_page.login("Admin", "")

    login_page.verify_required_message()


# TC-AUTH-005: Logout successfully
def test_logout_successfully(page):
    login_page = LoginPage(page)

    login_page.navigate()
    login_page.login("Admin", "admin123")

    login_page.verify_dashboard()

    login_page.logout()
    login_page.verify_login_page()
