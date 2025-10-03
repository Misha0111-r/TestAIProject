# Playwright configuration
config = {
    'timeout': 30000,
    'expect_timeout': 5000,
    'base_url': 'https://petstore.octoperf.com',
    'screenshot': 'only-on-failure',
    'video': 'retain-on-failure',
    'viewport': {
        'width': 1280,
        'height': 720
    },
    'browser': 'chromium',
    'headless': False
}