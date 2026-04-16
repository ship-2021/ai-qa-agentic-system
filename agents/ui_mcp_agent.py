from playwright.sync_api import sync_playwright


def run_mcp_ui_tests(steps):

    results = []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        for step in steps:

            try:
                action = step["action"]

                if action == "goto":
                    page.goto(step["value"])
                    results.append({"step": step, "status": "PASS"})

                elif action == "fill":
                    page.fill(step["selector"], step["value"])
                    results.append({"step": step, "status": "PASS"})

                elif action == "click":
                    page.click(step["selector"])
                    results.append({"step": step, "status": "PASS"})

                elif action == "assert_text":
                    text = page.inner_text(step["selector"])
                    status = "PASS" if step["contains"] in text else "FAIL"

                    results.append({
                        "step": step,
                        "status": status,
                        "actual": text
                    })

            except Exception as e:
                results.append({
                    "step": step,
                    "status": "FAIL",
                    "error": str(e)
                })

        browser.close()

    return results