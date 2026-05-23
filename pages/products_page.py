from selenium.webdriver.common.by import By
from utils.wait_utils import wait_for_element_clickable
from utils.wait_utils import wait_for_elements_present
from selenium.webdriver import ActionChains


class ProductsPage:
	def __init__(self, driver):
		self.driver = driver
		self.INPUT_SEARCH_PRODUCT_NAME = (By.ID,"search_product")
		self.SUBMIT_BUTTON = (By.ID,"submit_search")
		self.RESULTS = (By.CLASS_NAME,"product-image-wrapper")
		self.ADD_TO_CART_BUTTON = ((By.CLASS_NAME, "add-to-cart"))


	def fill_search_product_name(self, product_name):
		self.driver.find_element(*self.INPUT_SEARCH_PRODUCT_NAME).send_keys(product_name)
		wait_for_element_clickable(self.driver,self.SUBMIT_BUTTON).click()



	def get_results(self):
		return wait_for_elements_present(self.driver,self.RESULTS)


	def add_first_product(self):
		wait_for_elements_present(self.driver, self.RESULTS)
		products = self.get_results()
		first_product = products[0]

		ActionChains(self.driver).move_to_element(first_product).perform()
		add_button = first_product.find_element(*self.ADD_TO_CART_BUTTON)
		self.driver.execute_script("arguments[0].click();", add_button)

