from pages.home_page import HomePage
from pages.products_page import ProductsPage

def test_search_product_name(driver):
	home_page = HomePage(driver)
	home_page.open_site()
	home_page.accept_cookies_if_visible()
	home_page.click_products()
	print(driver.current_url)

	products = ProductsPage(driver)
	products.fill_search_product_name("dress")
	results = products.get_results()
	assert len(results) > 0
