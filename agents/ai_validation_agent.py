# def validate_ai_outputs(results):
#
#     validations = []
#
#     for r in results:
#
#         score = 0
#
#         if r["output"]:
#             score += 0.4
#
#         if isinstance(r["output"], dict):
#             score += 0.3
#
#         if r["status_code"] == 200:
#             score += 0.3
#
#         validations.append({
#             "input": r["input"],
#             "score": score,
#             "pass": score >= 0.7
#         })
#
#     return validations

# def validate_ai_outputs(results):
#
#     print("Validating results...")
#
#     validations = []
#
#     for r in results:
#
#         status_code = r.get("status_code", 0)
#         output = r.get("output", {})
#
#         # -------------------------
#         # REAL QA LOGIC
#         # -------------------------
#
#         if "error" in output:
#             status = "FAIL"
#             reason = output.get("message", "Error detected")
#
#         elif status_code >= 400:
#             status = "FAIL"
#             reason = f"HTTP error {status_code}"
#
#         else:
#             status = "PASS"
#             reason = "OK response"
#
#         validations.append({
#             "input": r["input"],
#             "status": status,
#             "reason": reason
#         })
#
#     return validations

import requests
import json
import re
import time

import validations
from deepeval.benchmarks import results

from agents.ai_util import normalize_confidence

OLLAMA_URL = "http://localhost:11434/api/generate"


# -----------------------------
# 🔥 PARSER (VERY IMPORTANT)
# -----------------------------
def parse_ai_response(text):

    try:
        return json.loads(text)
    except:
        pass

    # Remove markdown ```json ```
    text = re.sub(r"```.*?```", "", text, flags=re.DOTALL)

    # Extract JSON block
    match = re.search(r"\{.*\}", text, re.DOTALL)

    if match:
        try:
            return json.loads(match.group())
        except:
            pass

    return {
        "status": "FAIL",
        "reason": "AI output not parseable",
        "category": "system_error",
        "fix": "Model not following JSON contract",
        "confidence": 0.0
    }


# -----------------------------
# 🤖 AI CALL WITH RETRY
# -----------------------------
def call_ai(prompt):

    for attempt in range(3):

        try:
            print(f"📡 AI attempt {attempt + 1}")

            response = requests.post(
                OLLAMA_URL,
                json={
                    "model": "phi3",
                    "prompt": prompt,
                    "stream": False,
                    "format": "json",   # 🔥 THIS IS THE FIX
                    "options": {
                        "temperature": 0
                    }
                },
                timeout=120
            )

            raw = response.json().get("response", "")

            print("⬅️ AI response received")

            return parse_ai_response(raw)

        except Exception as e:
            print(f"❌ Attempt {attempt + 1} failed:", e)
            time.sleep(2)

    return {
        "status": "FAIL",
        "reason": "AI_FAILED_AFTER_RETRIES",
        "category": "system_error",
        "fix": "Check Ollama or model performance",
        "confidence": 0.0
    }


# -----------------------------
# 🧠 MAIN VALIDATION FUNCTION
# -----------------------------
def validate_ai_outputs(results):

    print("🧠 AI Reasoning Validation Running...")

    validations = []

    for i, r in enumerate(results):

        print(f"➡️ AI analyzing test {i+1}")

        prompt = f"""
You are a QA validator.

Return ONLY valid JSON.
Do NOT include explanation.
Do NOT include markdown.
Do NOT include text outside JSON.

Schema:
{{
  "status": "PASS" or "FAIL",
  "reason": "short reason",
  "category": "api | ui | auth | functional | system",
  "fix": "short fix",
  "confidence": number
}}




Test Input:
{r.get("input")}

Expected:
{r.get("expected")}

Actual Output:
{r.get("output")}

Status Code:
{r.get("status_code", "N/A")}
"""

        ai_result = call_ai(prompt)
        ai_result = normalize_confidence(ai_result)
        score = int(ai_result.get("confidence", 0) * 100)


        validations.append({
            "input": r.get("input"),
            "ai_analysis": ai_result,
            "score": score
        })

        # 🔥 IMPORTANT: avoid overload
        time.sleep(2)

    print("✅ VALIDATION LOOP COMPLETE")

    final_output = {
        "results": results,
        "validations": validations
    }

    with open("report.json", "w", encoding="utf-8") as f:
      json.dump(final_output, f, indent=2)

    print("📁 report.json saved successfully")

    return validations