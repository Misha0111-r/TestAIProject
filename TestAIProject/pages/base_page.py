from typing import Generator
from playwright.sync_api import Page

class BasePage:
    def __init__(self, page: Page):
        self.page = page
        self.base_url = 'https://petstore.octoperf.com'

    def navigate_to(self, path: str) -> None:
        """Navigate to a specific path in the application"""
        self.page.goto(f"{self.base_url}{path}")

    def get_title(self) -> str:
        """Get the current page title"""
        return self.page.title()

    def wait_for_url(self, url: str) -> None:
        """Wait for URL to be a specific value"""
        self.page.wait_for_url(url)