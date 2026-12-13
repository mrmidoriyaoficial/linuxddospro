
import requests
import time

print("================================")
print("       LINUX DDOS PRO")
print("================================")

URL = input("Introduce la URL: ").strip()

if not URL.startswith(("http://", "https://")):
    print("Error: URL no válida.")
    raise SystemExit

try:
    limite = int(input("Cantidad de solicitudes (1-1000): "))

    if not 1 <= limite <= 1000:
        raise ValueError

except ValueError:
    print("Introduce un número entre 1 y 1000.")
    raise SystemExit

exitos = 0
errores = 0

print("\nIniciando prueba...\n")

for numero in range(1, limite + 1):
    try:
        respuesta = requests.get(URL, timeout=5)

        print(f"[{numero}/{limite}] HTTP {respuesta.status_code}")

        if respuesta.ok:
            exitos += 1
        else:
            errores += 1

    except requests.RequestException as error:
        print(f"[{numero}/{limite}] Error: {error}")
        errores += 1

    time.sleep(1)

print("\n========== RESULTADOS ==========")
print(f"Total: {limite}")
print(f"Exitosas: {exitos}")
print(f"Errores: {errores}")
print("Prueba terminada.")
