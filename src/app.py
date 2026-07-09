from agent import chat

def main():
    print("=" * 55)
    print("  ✈️  AeroLR — Asistente de Atención al Cliente")
    print("=" * 55)
    print("Vuelos disponibles: LR101 · LR202 · LR303 · LR404")
    print("Escribí 'salir' para terminar.\n")

    history = []

    while True:
        user_input = input("Vos: ").strip()

        if not user_input:
            continue
        if user_input.lower() in ["salir", "exit", "quit"]:
            print("¡Hasta luego! Gracias por volar con AeroLR. ✈️")
            break

        response, history = chat(
            user_text=user_input,
            history=history,
        )

        print(f"\nAeroLR: {response}\n")
        print("-" * 55)


if __name__ == "__main__":
    main()