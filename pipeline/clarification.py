def request_clarification(intent_info):
    if not intent_info["ambiguous"]:
        return None

    distance = intent_info["assumptions"].get("distance", "unknown")

    if distance == "unspecified":
        return "Do you mean the closest vehicle or all nearby vehicles?"
    elif distance == "unknown":
        return "Could you specify what makes a vehicle dangerous or important?"
    else:
        return "Could you clarify your request?"
