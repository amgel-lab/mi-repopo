"""
    Las listas también almacena números y de hecho son ideales
    para eso. Python ofrece muchas herramientas que ayudan a trabajar de manera
    eficiente las listas de números.
"""

# Método range()
# Nos ayuda a generar fácilmente series de números
# Ejemplo:
print("Imprime los primeros 10 números")
for number in range(10):
    print(number)
first_10_numbers = list(range(10))
print(first_10_numbers)
print(" -------------------------------------------------------------- ")

print("Imprime los números del 5 al 9")
for number in range(5, 10):
    print(number)
numbers_5_to_9 = list(range(5, 10))
print(numbers_5_to_9)
print(" -------------------------------------------------------------- ")

print("Imprime los números pares del 0 al 10")
# Podemos usar el tercer parámetro para especificar el incremento
for number in range(0, 11, 2):
    print(number)
even_numbers = list(range(0, 11, 2))
print(even_numbers)
print(" -------------------------------------------------------------- ")

print("Imprime la tabla del 5")
for number in range(0, 51, 5):
    print(number)
tabla_del_5 = list(range(0, 51, 5))
print(tabla_del_5)
print(" -------------------------------------------------------------- ")

print("Generar una lista con los cuadrados de los primeros 10 números")
squares = []
for number in range(1,10):
    square = number**2
    squares.append(square)
print(squares)

print("----------------------------------------------------------------")

# Otro método built-in
digits = [1, 2, 3, 4, 5, 6, 7, 8, 9, 0]
print(min(digits)) # salida 0
print(max(digits)) # salida 9
print(sum(digits)) # salida 45


