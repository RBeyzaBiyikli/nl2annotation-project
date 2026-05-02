from pipeline.intent_analyzer import analyze_intent
from pipeline.nl2code import generate_code
from pipeline.executor import sandbox_execute
from pipeline.semantic_validator import semantic_validate
from pipeline.risk_manager import assess_risk
from pipeline.clarification import request_clarification

print("NL2Annotation system started. Type 'exit' to quit.\n")

while True:
    prompt = input("Enter your command: ")

    if prompt.lower() == "exit":
        print("Exiting system.")
        break

    objects = [
        {"id": 1, "x": 5, "y": 0},
        {"id": 2, "x": 20, "y": 0}
    ]
    ego = {"x": 0, "y": 0}

    # 🔹 INTENT ANALYSIS
    intent_info = analyze_intent(prompt)

    # 🔹 CLARIFICATION STEP (MUTLAKA WHILE İÇİNDE!)
    clarification = request_clarification(intent_info)
    if clarification:
        print("SYSTEM CLARIFICATION:", clarification)
        continue   # ← BU SADECE WHILE İÇİNDE OLABİLİR

    # 🔹 CODE GENERATION
    code = generate_code(intent_info["intent"], intent_info["assumptions"])

    ok, result = sandbox_execute(code, objects, ego)
    sem_ok, sem_msg = semantic_validate(prompt, result)
    risk = assess_risk(code)

    print("\n--- SYSTEM OUTPUT ---")
    print("PROMPT:", prompt)
    print("AMBIGUOUS:", intent_info["ambiguous"])
    print("CONFIDENCE:", intent_info["confidence"])
    print("ASSUMPTIONS:", intent_info["assumptions"])
    print("RESULT:", result)
    print("SEMANTIC CHECK:", sem_ok, sem_msg)
    print("RISK LEVEL:", risk)
    print("---------------------\n")
