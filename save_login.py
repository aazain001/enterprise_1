from playwright.sync_api import sync_playwright

REPORT_URL = "https://app.fabric.microsoft.com/groups/40def66e-beaa-4e53-b24e-6a528446483b/reports/9de03948-8ea1-47bf-9cd9-183e97ab3df1/d98e344d3040d548c9c4?experience=fabric-developer"

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto(REPORT_URL)
    print("Sign in in the browser window, then press Enter in this terminal...")
    input()
    context.storage_state(path="auth.json")
    print("Login saved to auth.json")
    browser.close()