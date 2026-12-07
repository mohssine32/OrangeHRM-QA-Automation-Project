
from playwright.sync_api import Page, expect


class LoginPage:

    def __init__(self, page: Page):
        self.page = page

        # Login page elements
        self.username_input = page.get_by_placeholder("Username")
        self.password_input = page.get_by_placeholder("Password")
        self.login_button = page.get_by_role("button", name="Login")
        self.error_message = page.locator(".oxd-alert-content-text")
        self.required_message = page.locator(".oxd-input-field-error-message")

        # Dashboard elements
        self.user_dropdown = page.locator(".oxd-userdropdown-tab")
        self.logout_option = page.get_by_text("Logout", exact=True)

def navigate(self):
    # Navigate to the OrangeHRM login page
    self.page.goto("https://opensource-demo.orangehrmlive.com/")

def login(self, username, password):
    # Enter the username in the username field
    self.username_input.fill(username)

    # Enter the password in the password field
    self.password_input.fill(password)

    # Click the Login button to submit the login form
    self.login_button.click()

def verify_error_message(self):
    # Verify that the error message is visible
    expect(self.error_message).to_be_visible()

def verify_required_message(self, count=1):
    # Verify the number of required field validation messages
    expect(self.required_message).to_have_count(count)

def verify_dashboard(self):
    # Verify that the user is successfully redirected to the Dashboard page
    expect(self.page).to_have_url(
        "https://opensource-demo.orangehrmlive.com/web/index.php/dashboard/index"
    )

def logout(self):
    # Click on the user dropdown menu
    self.user_dropdown.click()

    # Click on the Logout option to log out
    self.logout_option.click()

def verify_login_page(self):
    # Verify that the Login button is visible on the login page
    expect(self.login_button).to_be_visible()