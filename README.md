# 🧠 AI Agentic QA System (MCP Architecture)

An intelligent QA automation system built using **Agentic AI + MCP (Multi-Component Processing)** architecture.

This system combines:

* 🔌 API Testing
* 🌐 UI Testing (Playwright)
* 🤖 AI-based Validation (Ollama - Phi3)
* 📊 Dashboard Visualization (Streamlit)

---

## 🚀 Features

* Automated API testing (ReqRes API)
* UI automation using Playwright
* AI-powered validation of test results
* Confidence-based scoring system
* JSON report generation (`report.json`)
* Interactive dashboard using Streamlit
* MCP-based multi-agent orchestration

---

## 🏗️ MCP-Based Architecture

This system follows an **MCP (Multi-Component Processing)** architecture, where independent agents are orchestrated by a central controller.

```
        User Input (Requirements)
                    ↓
            MCP Controller (qa_graph)
                    ↓
    ┌──────────────┼──────────────┐
    ↓              ↓              ↓
Test Designer   Execution Agent   UI MCP Agent
                    ↓
        ┌──────────┴──────────┐
        ↓                     ↓
     API Tests           UI Tests (Playwright)
                    ↓
            AI Validation Agent
                    ↓
            Report Generator
                    ↓
            Streamlit Dashboard
```

---

## 🧠 Agents

### 1. Test Designer Agent

* Generates API and UI test cases from requirements

### 2. Execution Agent

* Runs API tests
* Delegates UI tests to UI agent

### 3. UI MCP Agent

* Handles UI automation
* Uses Playwright for browser control

### 4. AI Validation Agent

* Uses local LLM via Ollama (Phi3)
* Validates results
* Assigns PASS/FAIL + confidence score

### 5. MCP Controller (qa_graph)

* Orchestrates all agents
* Controls execution flow

---

## 📁 Project Structure

```
ai-qa-agentic-system/
│
├── agents/
│   ├── execution_agent.py
│   ├── ui_testing_agent.py
│   ├── ai_validation_agent.py
│   ├── ui_ai_brain.py
│   └── ui_mcp_agent.py
│
├── workflows/
│   └── qa_graph.py   # MCP Controller
│
├── main.py           # Entry point
├── ui_runner.py      # UI-only execution
├── dashboard.py      # Streamlit dashboard
├── report.json       # Generated output (ignored in git)
├── requirements.txt
├── README.md
└── .gitignore
```

---

## ⚙️ Setup

### 1. Clone Repository

```bash
git clone <your-repo-url>
cd ai-qa-agentic-system
```

### 2. Create Virtual Environment

```bash
python -m venv .venv
.venv\Scripts\activate   # Windows
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
playwright install
```

---

## 🤖 Setup AI (Ollama)

Install Ollama and run:

```bash
ollama run phi3
```

Ensure it runs on:

```
http://localhost:11434
```

---

## ▶️ Run Full QA Pipeline

```bash
python main.py
```

Output:

* Console logs
* `report.json` file

---

## 🎯 Run UI Agent Only

```bash
python ui_runner.py
```

---

## 📊 Run Dashboard

```bash
streamlit run dashboard.py
```

---

## 🧪 Example Test Cases

* GET users list
* GET single user
* POST login
* UI login page validation

---

## 📊 Output Example

* API Results (status codes, response)
* UI Results (pass/fail)
* AI Validation:

  * status (PASS / FAIL)
  * reason
  * category
  * fix suggestion
  * confidence score
  * final score (0–100)

---

## ⚠️ Known Issues

* ReqRes API requires API key (returns 401 without it)
* Local LLM (Phi3) may sometimes return inconsistent JSON
* Playwright requires browser installation
* UI tests depend on external site availability

---

## 🔮 Future Improvements

* Parallel agent execution (async MCP)
* Screenshot capture on UI failure
* AI-based test generation from requirements
* CI/CD integration (GitLab pipeline)
* Docker containerization
* Real-time dashboard updates

---

## 👨‍💻 Author

AI Agentic QA System built using modern multi-agent architecture 🚀

---

## 📌 Note

This project demonstrates an **MCP-inspired multi-agent system**, not a full production-grade MCP framework, but follows similar principles of modular orchestration and agent-based execution.

---
