def normalize_confidence(ai_result: dict):
    c = ai_result.get("confidence", 0)

    # case 1: model returns 0–100
    if c > 1:
        c = c / 100

    # clamp safe range
    c = max(0.0, min(1.0, c))

    ai_result["confidence"] = c
    return ai_result