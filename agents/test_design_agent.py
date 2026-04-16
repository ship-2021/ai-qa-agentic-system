def design_tests(requirements: str):
    """
    Test Designer Agent:
    Converts requirements → structured API + UI test cases
    """

    tests = [
        # ---------------- API TESTS ----------------
        {
            "type": "api",
            "input": "GET users list",
            "expected": "200 OK",
            "meta": {
                "endpoint": "/api/users",
                "method": "GET"
            }
        },
        {
            "type": "api",
            "input": "GET single user",
            "expected": "valid user object",
            "meta": {
                "endpoint": "/api/users/2",
                "method": "GET"
            }
        },
        {
            "type": "api",
            "input": "POST login",
            "expected": "token received",
            "meta": {
                "endpoint": "/api/login",
                "method": "POST"
            }
        },

        # ---------------- UI TESTS ----------------
        {
            "type": "ui",
            "input": "OPEN_DEMO_SITE",
            "expected": "site loads",
            "meta": {
                "url": "https://the-internet.herokuapp.com/login"
            }
        },
        {
            "type": "ui",
            "input": "LOGIN_PAGE_CHECK",
            "expected": "login success message",
            "meta": {
                "url": "https://the-internet.herokuapp.com/login"
            }
        }
    ]

    return {
        "requirements": requirements,
        "tests": tests
    }