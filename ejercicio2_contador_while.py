# Ejercicio 2 – Contador con while

# Pedimos al usuario un número entero positivo
num = int(input("Ingresa un número entero positivo: "))

# Inicializamos el contador en 1
contador = 1

# Usamos un ciclo while para contar desde 1 hasta el número ingresado
while contador <= num:
    print(contador)  # Imprimimos el número actual
    contador += 1    # Incrementamos el contador en 1
