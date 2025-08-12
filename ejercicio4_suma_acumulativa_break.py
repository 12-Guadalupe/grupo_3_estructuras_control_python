# Ejercicio 4 – Suma acumulativa con break

# Inicializamos la suma total en 0
suma_total = 0

while True:  # Bucle infinito que se romperá con break
    numero = float(input("Introduce un número (negativo para terminar): "))
    
    if numero < 0:
        # Si el número es negativo, salimos del ciclo
        break
    
    # Si el número es positivo o cero, lo sumamos a la suma total
    suma_total += numero

# Mostramos el resultado final de la suma
print(f"La suma total es: {suma_total}")
