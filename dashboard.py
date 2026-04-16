import streamlit as st
import json

st.set_page_config(page_title="AI QA Dashboard", layout="wide")

st.title("🧠 AI Agentic QA Dashboard")

# -----------------------------
# Load report.json
# -----------------------------
try:
    with open("report.json", "r") as f:
        data = json.load(f)
except FileNotFoundError:
    st.error("❌ report.json not found. Run main.py first.")
    st.stop()

# -----------------------------
# Summary
# -----------------------------
st.subheader("📊 Summary")

total_tests = len(data.get("results", []))
total_validations = len(data.get("validations", []))

col1, col2 = st.columns(2)

with col1:
    st.metric("Total Tests", total_tests)

with col2:
    st.metric("AI Validations", total_validations)

# -----------------------------
# Test Results
# -----------------------------
st.subheader("🧪 Test Results")

for item in data.get("results", []):
    with st.expander(f"{item.get('type')} - {item.get('input')}"):
        st.json(item)

# -----------------------------
# AI Validations
# -----------------------------
st.subheader("🧠 AI Reasoning Results")

for item in data.get("validations", []):
    with st.expander(f"{item.get('input')}"):
        st.json(item)

# -----------------------------
# Footer
# -----------------------------
st.markdown("---")
st.markdown("🚀 Built with AI Agentic QA System")