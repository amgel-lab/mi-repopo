"""
    Los podemos sumar (+) restar (-) multiplicar (*) dividir (/) elevar exponente (**2) obtener el módulo
    (%)
"""

number_1 = 35
number_2 = 15
sum = number_1 + number_2
difference = number_1 - number_2
mult = number_1 * number_2
cocient = number_1/number_2
power = number_1**2
modulo = number_1%number_2

print("sum:", sum, type(sum))
print("difference:", difference, type (difference))
print("mult:", mult, type (mult))
print("cocient:", cocient, type (cocient))
print("power (2):", power, type (power))
print("modulo:", modulo, type(modulo))

"""
Python llama floats a cualquier número decimal
"""

print("Floats")
print(0.2-0.2)
print(2*0.1)

"""
    Tomar en cuenta que en ocasiones podemos obtener un número arbitrario
    de número decimales en la respuesta.

    Eso pasa en muchos lenguajes de programación, pero no debemos preocuparnos :).
"""

# Imprimir la edad de alguien
age = 69
message = "Charly tiene " + str(age) + " años."
print(message)

"""
    TypeError: Pasa cuando Python no puede reconocer el tipo de información que se esta ultilizando.

    str()
"""

messsage_f = f"Charly tiene {age} años."
print(messsage_f)