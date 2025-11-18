"""
    Las tuplas son listas de elementos que no cambian de tamaño.
    Las tuplas son lustasinmutables.

    Se utilizan los parentesis() para definir una tupla
    o la palabra reservada tuple().

    Si tenemos un rectangulo que siempre va a tener cierto tamaño,
    podemos asegurar que su tamaño no va a cabiar si colocamos sus valores en una tabla.
"""

# Ejemplo de tuplas
dimensions = (200,50)
print(dimensions)
print(dimensions[0])
print(dimensions[1])
# dimensions[0]=300 #NO SE PUEDE (TypeError)

for dimension in dimensions:
    print(dimension)

"""
    No podemos modificar una tupla directamente, lo que si podemos hacer es cambiar la asignacion
    a una variable que almacena una tupla
"""

dimensions = (200, 50)
print(dimensions)
dimensions = (400, 50)
print(dimensions)
