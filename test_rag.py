from src.services.rag_retriever import retrieve_relevant_drugs

context = {
    "symptoms": "dolor de cabeza y fiebre",
    "allergies": "ninguna",
    "history": "ninguna"
}

results = retrieve_relevant_drugs(context)

print("Medicamentos recuperados:", len(results))
for d in results[:5]:
    print("-", d["generic_name"], "→", d["indications"])
