from agents.mcp_contoller import run_mcp_pipeline

if __name__ == "__main__":

    result = run_mcp_pipeline("Test Reqres API")

    import json
    print("\n===== FINAL RESULT =====\n")
    print(json.dumps(result, indent=2))