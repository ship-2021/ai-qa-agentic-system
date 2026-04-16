🧠 AI Agentic QA System

An AI-powered QA automation system that performs API testing, UI testing, and intelligent validation using LLMs.

🚀 Overview

This project is a multi-agent QA system where:

🔌 API tests are executed using requests
🌐 UI tests are executed using Playwright
🧠 AI validates results using a local LLM (Ollama - phi3)
📊 Results are saved and visualized in a dashboard
🏗️ Architecture
Test Design Agent → Execution Agent → AI Validation Agent → Report → Dashboard
Test Design Agent → creates test cases
Execution Agent → runs API + UI tests
AI Validation Agent → analyzes results
Dashboard → visualizes output
📁 Project Structure
ai-qa-agentic-system1/
│
├── agents/
│   ├── ai_util.py
│   ├── ai_validation_agent.py
│   ├── execution_agent.py
│   ├── mcp_controller.py
│   ├── test_design_agent.py
│   ├── ui_ai_brain.py
│   ├── ui_mcp_agent.py
│   ├── ui_runner.py
│   ├── ui_testing_agent.py
│
├── workflows/
│   └── qa_graph.py
│
├── main.py
├── dashboard.py
├── report.json
└── README.md
⚙️ Setup
1. Create Virtual Environment
python -m venv .venv
.venv\Scripts\activate
2. Install Dependencies
pip install requests streamlit playwright langgraph
3. Install Playwright Browsers
playwright install
4. Setup Ollama (LLM)
Install Ollama from: https://ollama.com
Pull model:
ollama pull phi3
Start server:
ollama serve
▶️ Run the Project
Run Full QA Pipeline
python main.py

This will:

Run API tests
Run UI tests
Run AI validation
Save results in report.json
Run Dashboard
streamlit run dashboard.py
📊 Output

Results are stored in:

report.json

Includes:

Test results
AI validation
Confidence score
Pass/Fail status
🧠 AI Validation

AI checks:

Expected vs actual output
Classifies issue (API/UI/Auth/System)
Suggests fix
Assigns confidence score (0–1)

Score calculation:

score = confidence × 100
⚠️ Notes
API Issue (ReqRes)

ReqRes now requires API key → you may see:

401 - missing_api_key

This is expected unless you add:

headers={"x-api-key": "your_key"}
UI Testing

Uses Playwright:

Opens browser
Runs login test
Validates UI response
📌 Current Capabilities

✅ API Testing
✅ UI Testing
✅ AI Validation
✅ Scoring System
✅ JSON Reporting
✅ Dashboard

🔮 Future Improvements
Parallel execution (MCP full async)
Screenshot capture for UI failures
CI/CD integration
Test auto-generation using AI
Advanced dashboard (charts, analytics)
🏁 Summary

This project is a mini AI QA platform combining:

Automation
AI reasoning
UI + API testing
Visualization

