from pages.home_page import HomePage
from pages.contact_page import ContactUs


def test_contact_form(driver):
	home_page = HomePage(driver)
	home_page.open_site()
	home_page.accept_cookies_if_visible()
	home_page.click_contact_us()
	assert "contact_us" in driver.current_url

	contact_page = ContactUs(driver)
	home_page.accept_cookies_if_visible()
	contact_page.fill_name_input("Denisa Radu")
	contact_page.fill_email_input("denissaradu16@icloud.com")
	contact_page.fill_subject_input("refund")
	contact_page.fill_message_input("refund received")
	contact_page.click_submit_button()
	driver.switch_to.alert.accept()
	print(contact_page.get_success_message())

	assert "Success! Your details have been submitted successfully." in contact_page.get_success_message()



