from ui_ai_brain import generate_ui_tests
from ui_mcp_agent import run_mcp_ui_tests


def run_ui_pipeline(requirements: str):

    print("🌐 MCP UI Pipeline Started...")

    # STEP 1 — AI generates UI steps
    ui_tests = generate_ui_tests(requirements)

    print(f"🧠 AI generated {len(ui_tests)} UI tests")

    # STEP 2 — MCP execution layer
    results = run_mcp_ui_tests(ui_tests)

    print("✅ MCP UI Pipeline Complete")

    return results