from langgraph.graph import StateGraph, END
from typing import TypedDict, List, Dict, Any

from agents.test_design_agent import design_tests
from agents.execution_agent import run_tests
from agents.ai_validation_agent import validate_ai_outputs


# -----------------------------
# STATE (STRICT + SAFE)
# -----------------------------
class QAState(TypedDict, total=False):
    requirements: str
    tests: List[Dict[str, Any]]
    results: List[Dict[str, Any]]
    validation: List[Dict[str, Any]]


# -----------------------------
# NODE 1: DESIGN TESTS
# -----------------------------
def design_node(state: QAState):
    requirements = state.get("requirements", "")

    tests = design_tests(requirements)

    return {
        **state,
        "tests": tests
    }


# -----------------------------
# NODE 2: EXECUTE TESTS
# -----------------------------
def execution_node(state: QAState):
    tests = state.get("tests", [])

    results = run_tests(tests)

    return {
        **state,
        "results": results
    }


# -----------------------------
# NODE 3: VALIDATE
# -----------------------------
def validation_node(state: QAState):
    results = state.get("results", [])

    validation = validate_ai_outputs(results)

    return {
        **state,
        "validation": validation
    }


# -----------------------------
# FINAL NODE (MANDATORY)
# -----------------------------
def final_node(state: QAState):
    return dict(state)   # IMPORTANT: ensures clean output


# -----------------------------
# BUILD GRAPH
# -----------------------------
workflow = StateGraph(QAState)

workflow.add_node("design", design_node)
workflow.add_node("execute", execution_node)
workflow.add_node("validate", validation_node)
workflow.add_node("final", final_node)

workflow.set_entry_point("design")

workflow.add_edge("design", "execute")
workflow.add_edge("execute", "validate")
workflow.add_edge("validate", "final")
workflow.add_edge("final", END)

qa_pipeline = workflow.compile()