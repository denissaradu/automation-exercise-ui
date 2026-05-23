from selenium.webdriver.common.by import By
from utils.wait_utils import wait_for_element_clickable
from selenium.common.exceptions import TimeoutException


class HomePage:
	def __init__(self, driver):
		self.driver = driver
		self.PRODUCTS = ("https://automationexercise.com/products")
		self.COOKIES = (By.CLASS_NAME,"fc-button-label")
		self.CONTACT_US = (By.CSS_SELECTOR, "a[href='/contact_us']")

	def open_site(self):
		self.driver.get("https://automationexercise.com/")

	def accept_cookies_if_visible(self):
		for _ in range(3):
			try:
				wait_for_element_clickable(self.driver, self.COOKIES, timeout=3).click()
			except TimeoutException:
				break

	def click_products(self):
		self.driver.get("https://automationexercise.com/products")



	def click_contact_us(self):
		wait_for_element_clickable(self.driver, self.CONTACT_US).click()


