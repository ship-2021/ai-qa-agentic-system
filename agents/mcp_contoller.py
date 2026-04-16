import json
from agents.test_design_agent import design_tests
from agents.execution_agent import run_tests
from agents.ai_validation_agent import validate_ai_outputs


def run_mcp_pipeline(requirements: str):

    print("🧠 MCP Controller Started")

    # 1. DESIGN
    tests = design_tests(requirements)

    # 2. EXECUTE (API + UI)
    results = run_tests(tests)

    # 3. AI VALIDATION
    validations = validate_ai_outputs(results)

    final_output = {
        "requirements": requirements,
        "results": results,
        "validation": validations
    }

    with open("report.json", "w") as f:
        json.dump(final_output, f, indent=2)

    print("📁 report.json saved")

    return final_output