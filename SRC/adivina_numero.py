"""
Juego: El Computador Adivina el Número
Utiliza búsqueda binaria con estructuras condicionales (if/elif/else)
y bucles (while) para adivinar un número secreto pensado por el usuario.
"""


def solicitar_limite_superior():
    """Solicita y valida el número máximo del rango de adivinanza."""
    # Bucle while para asegurar que el usuario ingrese un entero mayor o igual a 1
    while True:
        try:
            limite = int(input("Ingresa el número máximo del rango (ejemplo: 100): "))
            if limite >= 1:
                return limite
            print("Por favor, ingresa un número mayor o igual a 1.")
        except ValueError:
            print("Entrada inválida. Debes escribir un número entero.")


def leer_pista(numero_propuesto):
    """Pide al usuario una pista válida sobre el número propuesto por la máquina."""
    # Bucle while para validar que la respuesta sea 'm', 'n' o 'c'
    while True:
        print(f"\n¿Mi número es {numero_propuesto}?")
        print("  [M] Mi número es MAYOR")
        print("  [N] Mi número es MENOR")
        print("  [C] ¡CORRECTO! Adivinaste")
        respuesta = input("Elige M, N o C: ").strip().lower()

        if respuesta in ("m", "n", "c"):
            return respuesta
        print("Opción no válida. Escribe 'M', 'N' o 'C'.")


def jugar():
    """Ejecuta la lógica principal del juego."""
    print("=== BIENVENIDO: EL COMPUTADOR ADIVINA TU NÚMERO ===")
    print("Piensa en un número entero dentro del rango que elijas.")

    bajo = 1
    alto = solicitar_limite_superior()
    intentos = 0
    adivinado = False

    # Bucle principal: continúa mientras exista un rango válido y no se haya acertado
    while bajo <= alto and not adivinado:
        # Estrategia de búsqueda binaria: siempre prueba el punto medio
        intento = (bajo + alto) // 2
        intentos += 1

        pista = leer_pista(intento)

        # Estructuras condicionales para ajustar el rango según la pista del usuario
        if pista == "c":
            adivinado = True
            print(f"\n¡Genial! Adiviné tu número ({intento}) en {intentos} intento(s).")
        elif pista == "m":
            # El número secreto es mayor, así que descartamos la mitad inferior
            bajo = intento + 1
        elif pista == "n":
            # El número secreto es menor, así que descartamos la mitad superior
            alto = intento - 1

    # Si el rango se agota sin acierto, significa que hubo pistas contradictorias
    if not adivinado:
        print("\nHmm... parece que hubo pistas contradictorias y no quedó ningún número posible.")


def main():
    """Controla la repetición de partidas completas."""
    jugar_de_nuevo = "s"

    # Bucle while externo para permitir jugar varias rondas
    while jugar_de_nuevo == "s":
        jugar()
        jugar_de_nuevo = input("\n¿Quieres jugar otra ronda? (s/n): ").strip().lower()

    print("¡Gracias por jugar! Hasta la próxima.")


if __name__ == "__main__":
    main()