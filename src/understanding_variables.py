message = "This is my first variable!"
another_message = "Variables are used to store information."

print(message)
print(another_message)
print(message, message, another_message, message)

"""
Arriba las chivas

- los nombres de las variables no pueden llevar espacios
- ni caracteres especiales como ! @ # $ % ^ & * ( ) - + =
- ni empezar con numeros 1 2 3 4 5 6 7 8 9 0
- ni usar palabras reservadas del lenguaje como def, print, if, else, while, for, etc.
- los nombres de las variables deben ser cortos, pero descriptivos
- letras minusculas y guiones bajos _ son recomendados para separar palabras en nombres de variables


"""

python_message = "Hola amigo Python"
print(python_message, "Carlos")
print(python_message, "Mercurio")
print(python_message, "Paulo Cohelo")

print(python_message)

"""
Traceback: Es un registro de donde el interprete tuvo problemas al intentar ejecutar el codigo.

Ejemplo: 

Traceback (most recent call last):
  File "C:\Users\angel\python_projects\test_project\src\understanding_variables.py", line 27, in <module>
    print(python_mesage)
          ^^^^^^^^^^^^^
NameError: name 'python_mesage' is not defined. Did you mean: 'python_message'?

NameError: Significa que olvidamos establecer el valor de una variable antes de utilizar o que cometimos un error al ingresar el nombre de la variable.

"""