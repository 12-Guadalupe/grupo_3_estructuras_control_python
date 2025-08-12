# Ejercicio 3 – Tabla de multiplicar con for

# Pedimos al usuario un número
numero = int(input("Ingresa un número para mostrar su tabla de multiplicar: "))

# Usamos un ciclo for para multiplicar el número del 1 al 10
for i in range(1, 11):  # i va desde 1 hasta 10 inclusive
    resultado = numero * i
    print(f"{numero} x {i} = {resultado}")
