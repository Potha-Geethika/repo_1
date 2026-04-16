import pytest
import sys
import os
# Ensure playwright/ directory is on path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pages.login_screen_for_recruiters_page import LoginScreenForRecruitersPage

def test_login_screen_for_recruiters(page):
    # Initialize the page object
    login_page = LoginScreenForRecruitersPage(page)

    # Step 1: Navigate to the login screen
    login_page.navigate_to_login_screen()
    login_page.take_screenshot("navigated_to_login_screen")

    # Step 2: Verify the login screen is displayed
    assert login_page.is_element_visible("Continue as Organization"), "Login screen is not displayed."

    # Step 3: Click "Continue as Organization"
    login_page.click_continue_as_organization()
    login_page.take_screenshot("clicked_continue_as_organization")

    # Step 4: Verify organization login form is shown
    assert login_page.is_element_visible("Email ID"), "Email ID field is not visible."
    assert login_page.is_element_visible("Password"), "Password field is not visible."

    # Step 5: Enter valid email ID and password
    login_page.enter_email_id()
    login_page.enter_password()
    login_page.take_screenshot("entered_credentials")

    # Step 6: Click the Login button
    login_page.click_login_button()
    login_page.take_screenshot("clicked_login_button")

    # Step 7: Verify login is successful and recruiter is redirected to the dashboard
    login_page.verify_login_success()
    login_page.take_screenshot("login_successful_and_redirected")