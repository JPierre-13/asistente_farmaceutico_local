from src.dialog.dialog_manager import DialogManager

def run():
    dm = DialogManager()
    print("🟢 Asistente farmacéutico iniciado.")
    print("Escribe 'salir' para finalizar.\n")

    user_input = ""
    response = dm.next(user_input)
    print("Asistente:", response)

    while True:
        user_input = input("\nUsuario: ").strip()

        if user_input.lower() in ["salir", "exit", "quit"]:
            print("Asistente: Gracias por tu consulta. Cuídate.")
            break

        response = dm.next(user_input)
        print("Asistente:", response)

        if dm.state.name == "END":
            break


if __name__ == "__main__":
    run()
