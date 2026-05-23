from selenium.webdriver.common.by import By
from utils.wait_utils import wait_for_element_visible

class ContactUs:
	def __init__(self,driver):
		self.driver = driver
		self.NAME_INPUT = (By.NAME, "name")
		self.EMAIL_INPUT = (By.NAME, "email")
		self.SUBJECT_INPUT = (By.NAME, "subject")
		self.MESSAGE_INPUT = (By.ID, "message")
		self.SUBMIT_BUTTON = (By.NAME, "submit")
		self.SUCCESS_MESSAGE = (By.CLASS_NAME, "alert-success")


	def fill_name_input(self, name):
		self.driver.find_element(*self.NAME_INPUT).send_keys(name)

	def fill_email_input(self, email):
		self.driver.find_element(*self.EMAIL_INPUT).send_keys(email)

	def fill_subject_input(self, subject):
		self.driver.find_element(*self.SUBJECT_INPUT).send_keys(subject)

	def fill_message_input(self, message):
		self.driver.find_element(*self.MESSAGE_INPUT).send_keys(message)

	def click_submit_button(self):
		self.driver.find_element(*self.SUBMIT_BUTTON).click()

	def get_success_message(self):
		return wait_for_element_visible(self.driver,self.SUCCESS_MESSAGE).text

