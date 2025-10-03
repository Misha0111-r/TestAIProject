from typing import List
from playwright.sync_api import Page, expect
from pages.base_page import BasePage

class MainPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.sign_in_link = page.get_by_role("link", name="Sign In")
        self.search_input = page.get_by_role("textbox")
        self.search_button = page.get_by_role("button", name="Search")
        self.shopping_cart_link = page.get_by_role("link", name="", has_text="Cart")
        self.help_link = page.get_by_role("link", name="?")

    def navigate(self) -> None:
        """Navigate to the main page"""
        self.navigate_to("/actions/Catalog.action")

    def get_category_links(self) -> List[str]:
        """Get all pet category names"""
        categories = self.page.get_by_role("link").all()
        return [cat.text_content() for cat in categories if cat.text_content() in ["Fish", "Dogs", "Reptiles", "Cats", "Birds"]]

    def click_category(self, category_name: str) -> None:
        """Click on a specific category"""
        self.page.get_by_role("link", name=category_name).first.click()

    def search_for(self, query: str) -> None:
        """Perform a search"""
        self.search_input.fill(query)
        self.search_button.click()

    def go_to_sign_in(self) -> None:
        """Click the sign in link"""
        self.sign_in_link.click()

    def go_to_shopping_cart(self) -> None:
        """Click the shopping cart link"""
        self.shopping_cart_link.click()