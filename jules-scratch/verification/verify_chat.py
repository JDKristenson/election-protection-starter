import re
from playwright.sync_api import sync_playwright, expect

def run(playwright):
    browser = playwright.chromium.launch(headless=True)
    page = browser.new_page()

    # 1. Navigate to the app
    page.goto("http://localhost:5174")

    # Debug: Print page content
    print("--- PAGE CONTENT ---")
    print(page.content())
    print("--- END PAGE CONTENT ---")

    # 2. Type a message
    user_message = "Hello, this is a test."
    page.get_by_placeholder("Type your message...").fill(user_message)

    # 3. Click send
    page.get_by_role("button", name="Send").click()

    # 4. Assert that the user's message appears
    expect(page.get_by_text(user_message)).to_be_visible()

    # 5. Wait for and assert the bot's response
    # The expected response is "You said: "[user_message]". This is a mock response."
    bot_response_regex = re.compile(f'You said: "{user_message}". This is a mock response.')
    expect(page.get_by_text(bot_response_regex)).to_be_visible(timeout=5000)

    # 6. Take a screenshot
    page.screenshot(path="jules-scratch/verification/chat_verification.png")

    browser.close()

with sync_playwright() as playwright:
    run(playwright)
