from config import APP_URL, APP_EMAIL, APP_PASSWORD
from element_utils import ElementUtils

class LoginScreenForRecruitersPage(ElementUtils):
    def __init__(self, page):
        super().__init__(page)

    def navigate_to_login_screen(self):
        self.navigate_to(APP_URL)

    def click_continue_as_organization(self):
        self.click_element("Continue as Organization")

    def enter_email_id(self):
        self.enter_text("Email ID", APP_EMAIL)

    def enter_password(self):
        self.enter_text("Password", APP_PASSWORD)

    def click_login_button(self):
        self.click_element("Sign In")

    def verify_login_success(self):
        self.wait_for_element("Dashboard", timeout=10)

    def login_as_recruiter(self):
        self.navigate_to_login_screen()
        self.click_continue_as_organization()
        self.enter_email_id()
        self.enter_password()
        self.click_login_button()
        self.verify_login_success()