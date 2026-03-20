import time
import sys

def simular_cruce_interactivo():
    # Definición de fases del cruce (Calle A | Calle B)
    # Formato: (Luz A, Luz B, Duración, Mensaje)
    fases = [
        ("VERDE", "ROJO", 7, "A avanza 🟢 | B espera 🔴"),
        ("AMARILLO", "ROJO", 3, "A frena  🟠 | B espera 🔴"),
        ("ROJO", "VERDE", 7, "A espera 🔴 | B avanza 🟢"),
        ("ROJO", "AMARILLO", 3, "A espera 🔴 | B frena  🟠")
    ]

    print("--- 🚦 INICIANDO SISTEMA DE CONTROL DE TRÁFICO 🚦 ---")
    print("Hora actual: 08:00 AM")
    print("ESTADO: Se ha encendido el semáforo.\n")

    try:
        # Simulamos el ciclo hasta que "llegue" el mediodía
        # En esta simulación haremos 3 ciclos completos para representar el paso del tiempo
        for ciclo in range(3):
            print(f"--- Ciclo de Tráfico #{ciclo + 1} ---")
            for luz_a, luz_b, duracion, msg in fases:
                print(f"\n[CRUCE]: {msg}")
                
                for restante in range(duracion, 0, -1):
                    sys.stdout.write(f"\rCambio de fase en: {restante}s... ")
                    sys.stdout.flush()
                    time.sleep(1)
                print() # Salto de línea al terminar la fase

        print("\n-----------------------------------------")
        print("Hora actual: 12:00 PM (Mediodía)")
        print("ESTADO: Se apaga el semáforo.")
        print("-----------------------------------------")

    except KeyboardInterrupt:
        print("\n\nSISTEMA INTERRUMPIDO: Modo intermitente de emergencia activado.")

if __name__ == "__main__":
    simular_cruce_interactivo()
