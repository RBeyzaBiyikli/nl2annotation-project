def semantic_validate(prompt, result):
    if "en yakin" in prompt and len(result) != 1:
        return False, "Semantic mismatch: expected exactly one object"
    return True, "Semantic match"
