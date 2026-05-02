print("### NEW INTENT ANALYZER LOADED ###")

def analyze_intent(prompt):
    prompt = prompt.lower()

    ambiguous = False
    confidence = 0.9
    assumptions = {}

    if "closest" in prompt or "close to the ego" in prompt:
        assumptions["distance"] = "minimum"
        ambiguous = False
        confidence = 0.95

    elif "nearby" in prompt or "around" in prompt:
        assumptions["distance"] = "unspecified"
        ambiguous = True
        confidence = 0.6

    else:
        assumptions["distance"] = "unknown"
        ambiguous = True
        confidence = 0.4

    intent = "select_objects"

    return {
        "intent": intent,
        "ambiguous": ambiguous,
        "confidence": confidence,
        "assumptions": assumptions
    }
