import requests
from agents.ui_testing_agent import run_ui_tests
import json

BASE_URL = "https://reqres.in/api"


# -----------------------------
# 🔌 API EXECUTOR
# -----------------------------
def run_api_tests(api_tests):
    print("🔌 Running API tests...")

    results = []

    for t in api_tests:
        print(f"🔌 Running API test: {t.get('input')}")

        try:
            if "login" in t.get("input", "").lower():
                response = requests.post(
                    f"{BASE_URL}/login",
                    json={
                        "email": "eve.holt@reqres.in",
                        "password": "cityslicka"
                    },
                    timeout=30
                )

            elif "single user" in t.get("input", "").lower():
                response = requests.get(f"{BASE_URL}/users/2", timeout=30)

            else:
                response = requests.get(f"{BASE_URL}/users", timeout=30)

            results.append({
                "type": "api",
                "input": t.get("input"),
                "expected": t.get("expected"),
                "status_code": response.status_code,
                "output": response.json()
            })

        except Exception as e:
            results.append({
                "type": "api",
                "input": t.get("input"),
                "status_code": 500,
                "error": str(e)
            })

    return results


# -----------------------------
# 🌐 UI EXECUTOR
# -----------------------------
def run_ui_tests_safe(ui_tests):
    print("🌐 Running UI tests...")

    try:
        return run_ui_tests(ui_tests)
    except Exception as e:
        return [{
            "type": "ui",
            "input": "UI_PIPELINE_ERROR",
            "status": "FAIL",
            "error": str(e)
        }]


# -----------------------------
# 🧠 MAIN EXECUTION AGENT (FIXED)
# -----------------------------
def run_tests(tests):

    # ✅ STEP 0: HARD SAFETY LAYER (IMPORTANT FIX)
    if isinstance(tests, str):
        try:
            tests = json.loads(tests)
        except:
            raise ValueError("tests is string but not valid JSON")

    if isinstance(tests, dict):
        tests = tests.get("tests", [])

    if not isinstance(tests, list):
        raise ValueError(f"Invalid tests format: {type(tests)}")

    # -----------------------------
    # SPLIT TESTS
    # -----------------------------
    api_tests = [t for t in tests if t.get("type") == "api"]
    ui_tests = [t for t in tests if t.get("type") == "ui"]

    results = []

    # -----------------------------
    # RUN API
    # -----------------------------
    if api_tests:
        results.extend(run_api_tests(api_tests))

    # -----------------------------
    # RUN UI
    # -----------------------------
    if ui_tests:
        results.extend(run_ui_tests_safe(ui_tests))

    return results