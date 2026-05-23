from selenium.webdriver.common.by import By
from utils.wait_utils import wait_for_element_clickable

class LoginPage:
	def __init__(self,driver):
		self.driver = driver
		self.SIGNUP_LOGIN = (By.CSS_SELECTOR,"a[href='/login']")
		self.LOGIN_EMAIL_INPUT = (By.CSS_SELECTOR,"input[data-qa='login-email']")
		self.LOGIN_PASSWORD_INPUT = (By.NAME,"password")
		self.LOGIN_BUTTON =(By.CSS_SELECTOR,"button[data-qa='login-button']")
		self.SIGNUP_NAME_INPUT = (By.NAME,"name")
		self.SIGNUP_EMAIL_INPUT = (By.CSS_SELECTOR,"input[data-qa='signup-email']")
		self.SIGNUP_BUTTON = (By.CSS_SELECTOR,"button[data-qa='signup-button']")
		self.ERROR_MESSAGE = (By.XPATH, "//*[contains(text(),'Your email or password is incorrect')]")

	def click_signup_login(self):
		wait_for_element_clickable(self.driver,self.SIGNUP_LOGIN).click()

	def fill_login_email_input(self,email):
		self.driver.find_element(*self.LOGIN_EMAIL_INPUT).send_keys(email)

	def fill_login_password_input(self,password):
		self.driver.find_element(*self.LOGIN_PASSWORD_INPUT).send_keys(password)

	def click_login(self):
		self.driver.find_element(*self.LOGIN_BUTTON).click()

	def fill_signup_name_input(self,name):
		self.driver.find_element(*self.SIGNUP_NAME_INPUT).send_keys(name)

	def fill_signup_email_input(self,email):
		self.driver.find_element(*self.SIGNUP_EMAIL_INPUT).send_keys(email)

	def click_signup(self):
		self.driver.find_element(*self.SIGNUP_BUTTON).click()

	def get_error_message(self):
		return self.driver.find_element(*self.ERROR_MESSAGE).text

