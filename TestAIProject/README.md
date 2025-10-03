# JPetStore Playwright Test Automation

This project contains automated tests for the JPetStore Demo application using Playwright with Python.

## Project Structure

```
tests/
  ├── conftest/
  │   └── __init__.py      # Pytest fixtures and configuration
  ├── test_main_page.py    # Main page tests
  └── ...
pages/
  ├── base_page.py         # Base page object with common methods
  ├── main_page.py         # Main page object with page-specific methods
  └── ...
utils/                     # Utility functions and helpers
playwright.config.py       # Playwright configuration
pytest.ini                 # Pytest configuration
```

## Setup

1. Install Python 3.8 or higher
2. Install dependencies:
   ```
   pip install pytest playwright pytest-playwright
   ```
3. Install Playwright browsers:
   ```
   playwright install
   ```

## Running Tests

To run all tests:
```
pytest
```

To run smoke tests only:
```
pytest -m smoke
```

To run regression tests only:
```
pytest -m regression
```

## Test Categories

- **Smoke Tests**: Basic functionality tests marked with @pytest.mark.smoke
- **Regression Tests**: More comprehensive tests marked with @pytest.mark.regression

## Page Objects

The project uses the Page Object Model (POM) pattern:

- **BasePage**: Contains common methods used across all pages
- **MainPage**: Contains methods specific to the main page functionality

## Configuration

- **playwright.config.py**: Contains Playwright-specific configuration
- **pytest.ini**: Contains pytest configuration and custom markers