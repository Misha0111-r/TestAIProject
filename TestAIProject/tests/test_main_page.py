import pytest
from playwright.sync_api import Page, expect
from pages.main_page import MainPage

@pytest.mark.smoke
def test_main_page_navigation(page: Page):
    """
    Test basic navigation to the main page
    Verify title and URL are correct
    """
    main_page = MainPage(page)
    main_page.navigate()
    
    expect(page).to_have_title("JPetStore Demo")
    expect(page).to_have_url("https://petstore.octoperf.com/actions/Catalog.action")

@pytest.mark.smoke
def test_main_page_elements(page: Page):
    """
    Test that all main page elements are present and visible
    """
    main_page = MainPage(page)
    main_page.navigate()
    
    # Verify main navigation elements
    expect(main_page.sign_in_link).to_be_visible()
    expect(main_page.search_input).to_be_visible()
    expect(main_page.search_button).to_be_visible()
    expect(main_page.shopping_cart_link).to_be_visible()
    expect(main_page.help_link).to_be_visible()

@pytest.mark.regression
def test_category_navigation(page: Page):
    """
    Test navigation through all pet categories
    """
    main_page = MainPage(page)
    main_page.navigate()
    
    categories = main_page.get_category_links()
    assert len(categories) == 5, "Expected 5 category links"
    
    for category in categories:
        main_page.click_category(category)
        expect(page).to_have_url(f"https://petstore.octoperf.com/actions/Catalog.action?viewCategory=&categoryId={category.upper()}")
        main_page.navigate()  # Go back to main page

@pytest.mark.smoke
def test_search_functionality(page: Page):
    """
    Test the search functionality
    """
    main_page = MainPage(page)
    main_page.navigate()
    
    test_search = "Fish"
    main_page.search_for(test_search)
    # Add assertions for search results when implemented

@pytest.mark.regression
def test_navigation_links(page: Page):
    """
    Test navigation links functionality
    """
    main_page = MainPage(page)
    main_page.navigate()
    
    # Test sign in navigation
    main_page.go_to_sign_in()
    expect(page).to_have_url(lambda url: "Account.action" in url)
    
    # Go back to main page
    main_page.navigate()
    
    # Test shopping cart navigation
    main_page.go_to_shopping_cart()
    expect(page).to_have_url(lambda url: "Cart.action" in url)