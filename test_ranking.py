from src.services.drug_selector import select_best_drug

context = {
    "symptoms": "dolor de cabeza y fiebre",
    "allergies": "ninguna",
    "history": "ninguna"
}

result = select_best_drug(context)

print(result)
