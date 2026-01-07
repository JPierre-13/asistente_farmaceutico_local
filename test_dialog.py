from src.dialog.dialog_manager import DialogManager

dm = DialogManager()

inputs = [
    "",
    "tengo dolor de cabeza y fiebre",
    "soy alérgico a la penicilina",
    "no tengo enfermedades crónicas",
    ""
]

for user_input in inputs:
    response = dm.next(user_input)
    print("Asistente:", response)

print("\nContexto recopilado:")
print(dm.context)
