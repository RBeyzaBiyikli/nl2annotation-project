def generate_code(intent, assumptions):
    threshold = assumptions.get("distance_threshold", 10)

    code = f"""
def annotate(objects, ego):
    selected = []
    for obj in objects:
        dist = ((obj['x']-ego['x'])**2 + (obj['y']-ego['y'])**2)**0.5
        if dist < {threshold}:
            selected.append(obj)
    return selected
"""
    return code

