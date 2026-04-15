# --- CALCULADORA DE MOTOS ---
precio_xr = 45000
precio_wave = 25000

print("1. Honda XR 150 | 2. Honda Wave")
modelo = input("Elegí el modelo (1 o 2): ")
dias = int(input("¿Cuántos días?: "))

if modelo == "1":
    total = precio_xr * dias
else:
    total = precio_wave * dias

if dias > 3:
    total = total * 0.9
    print("¡Descuento aplicado!")

print(f"Total a cobrar: ${total}")