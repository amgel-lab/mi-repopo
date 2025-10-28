"""

Un string es de manera sencilla una serie de caracteres

En Python todo lo que se ENCUENTRE DENTRO DE COMILLA SIMPLES ' ' O DOBLES " " es considerado un STRING.

Por ejemplo:

"Esto es un string"
'Esto tambien es un string'

'Le dije a mi amigo, "Python es mi lenguaje favorito"'
"El lenguaje 'PYTHON' lleva el nombre en honor a Monty Python, no por la serpiente."

"""

# STRINGS

name = "clase de programacion"
print(name)
print()
print(name.title())
print()
print(name)
print()


"""
    Un método es una acción que Python puede realizar en un fragmento de datos o sobre una variable.

    El punto (.) después de una variable string seguido del método title() dice que se tiene 
    que ejecutar el método title() de la variable name.

    Todos los métodos van seguidos de paréntesis porque en ocasiones necesitan información adicional
    para funcionar, lo cual iria dentro de los parénteis.

    En esta ocasión el método .title() no requiere información adicional para ejecutarse.

"""

# OTROS MÉTODOS
print("Para mayúsculas", name.upper())
print("Para minúsculas", name.lower())

# CONCATENACIÓN DE STRINGS
first_name = "angel"
last_name = "mercado"
full_name = first_name + " " + last_name
print(full_name)

print("Hola, " + full_name.title() + "!")
