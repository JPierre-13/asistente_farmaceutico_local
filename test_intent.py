from src.services.intent_classifier import detect_intent

tests = [
    "tengo dolor de cabeza",
    "soy alérgico a la penicilina",
    "puedo mezclar ibuprofeno y alcohol"
]

for t in tests:
    print(t, "→", detect_intent(t))
