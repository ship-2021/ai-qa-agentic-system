from playwright.sync_api import sync_playwright


def run_ui_tests(ui_tests):

    results = []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context()
        page = context.new_page()

        for test in ui_tests:

            print(f"🧪 UI test: {test['input']}")

            try:
                if test["input"] == "OPEN_DEMO_SITE":

                    page.goto("https://the-internet.herokuapp.com/login")
                    results.append({
                        "type": "ui",
                        "input": test["input"],
                        "status": "PASS",
                        "output": "Site opened"
                    })

                elif test["input"] == "LOGIN_PAGE_CHECK":

                    page.fill("#username", "tomsmith")
                    page.fill("#password", "SuperSecretPassword!")
                    page.click("button[type='submit']")

                    text = page.inner_text("#flash")

                    results.append({
                        "type": "ui",
                        "input": test["input"],
                        "status": "PASS" if "You logged into a secure area" in text else "FAIL",
                        "output": text
                    })

            except Exception as e:
                results.append({
                    "type": "ui",
                    "input": test["input"],
                    "status": "FAIL",
                    "error": str(e)
                })

        browser.close()

    return results