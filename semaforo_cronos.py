import time
import sys

def simular_cruce_con_peatones(ciclos=2):
    # Fases del cruce: (Luz A, Luz B, Duración, Mensaje, Peatones)
    # Peatones solo cruzan cuando A y B están en ROJO.
    fases = [
        ("VERDE", "ROJO", 7, "Vehículos Calle A avanzan 🟢 | Calle B espera 🔴", "ESPERAR ✋"),
        ("AMARILLO", "ROJO", 3, "Vehículos Calle A frenan  🟠 | Calle B espera 🔴", "ESPERAR ✋"),
        ("ROJO", "VERDE", 7, "Vehículos Calle A esperan 🔴 | Calle B avanza 🟢", "ESPERAR ✋"),
        ("ROJO", "AMARILLO", 3, "Vehículos Calle A esperan 🔴 | Calle B frena  🟠", "ESPERAR ✋"),
        # NUEVA FASE PEATONAL
        ("ROJO", "ROJO", 15, "Vehículos: TODO EL CRUCE EN ROJO 🔴🔴", "PEATONES: ¡CRUCE SEGURO! 🚶‍♂️🚶‍♀️")
    ]

    print("--- 🚦 SISTEMA DE CONTROL CON PASO PEATONAL 🚦 ---")
    print("Hora: 08:00 AM | [ESTADO]: Se ha encendido el semáforo.\n")

    try:
        for i in range(ciclos):
            print(f"--- INICIO CICLO #{i + 1} ---")
            for luz_a, luz_b, duracion, msg_v, msg_p in fases:
                print(f"\n[TRÁFICO]: {msg_v}")
                print(f"[ACCIÓN]: {msg_p}")
                
                for restante in range(duracion, 0, -1):
                    # El prefijo \r permite sobrescribir la línea en la consola
                    sys.stdout.write(f"\rCambio en: {restante:02d}s... ")
                    sys.stdout.flush()
                    time.sleep(1)
                print() # Salto de línea al terminar la fase

        print("\n" + "="*45)
        print("Hora: 12:00 PM | [ESTADO]: Se apaga el semáforo.")
        print("="*45)

    except KeyboardInterrupt:
        print("\n\n🛑 Sistema apagado manualmente.")

if __name__ == "__main__":
    # Ejecutamos la simulación
    simular_cruce_con_peatones(ciclos=1)
