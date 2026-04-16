import json

def generate_ui_tests(requirements: str):

    # In real MCP → this will be LLM
    # For now stable deterministic structure

    return [
        {
            "action": "goto",
            "value": "https://the-internet.herokuapp.com/login"
        },
        {
            "action": "fill",
            "selector": "#username",
            "value": "tomsmith"
        },
        {
            "action": "fill",
            "selector": "#password",
            "value": "SuperSecretPassword!"
        },
        {
            "action": "click",
            "selector": "button[type='submit']"
        },
        {
            "action": "assert_text",
            "selector": "#flash",
            "contains": "You logged into a secure area"
        }
    ]