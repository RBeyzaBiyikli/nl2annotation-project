def assess_risk(code):
    if "for obj in objects" in code:
        return "low"
    return "medium"
