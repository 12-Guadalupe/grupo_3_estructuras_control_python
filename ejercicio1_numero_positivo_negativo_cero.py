# grupoX_estructuras_control.py

# Ejercicio 1 – Número positivo, negativo o cero

# Pedimos al usuario que ingrese un número (se convierte a float para permitir decimales)
numero = float(input("Ingresa un número: "))

# Usamos condicionales para determinar si el número es positivo, negativo o cero
if numero > 0:
    print("El número es positivo.")
elif numero < 0:
    print("El número es negativo.")
else:
    print("El número es cero.")
