from pages.home_page import HomePage
from pages.login_page import LoginPage

def test_invalid_login(driver):
	home_page = HomePage(driver)
	home_page.open_site()
	home_page.accept_cookies_if_visible()

	login_page = LoginPage(driver)
	login_page.click_signup_login()
	home_page.accept_cookies_if_visible()

	login_page.fill_login_email_input("denissaradu@icloud.coom")
	login_page.fill_login_password_input("denisssaaa")
	login_page.click_login()

	assert "Your email or password is incorrect!" in login_page.get_error_message()