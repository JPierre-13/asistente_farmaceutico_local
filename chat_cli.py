from src.dialog.dialog_manager import DialogManager

def main():
    dm = DialogManager()

    print("\n🟢 Asistente farmacéutico iniciado")
    print("Escribe 'salir' para terminar\n")

    # Primer mensaje automático
    response = dm.next("")
    print("Asistente:", response)

    while dm.state.name != "END":
        # Estados que NO requieren input del usuario
        if dm.state.name in ["VALIDATION", "RECOMMENDATION"]:
            response = dm.next("")
            print("\nAsistente:", response)
            continue

        user_input = input("\nUsuario: ")

        if user_input.lower() == "salir":
            break

        response = dm.next(user_input)
        print("\nAsistente:", response)

    print("\n🟢 Conversación finalizada")

if __name__ == "__main__":
    main()
