# LISTAS
"""
    Las listas nos permiten almacenar información en un lugar, 'la cantidad que tengas': ya sean pocos
    elementos o millones de elementos.

    Se recomienda nombrar una variable del tipo lista en PLURAL.

    En Python los corchetes [] indican o definen una lista, los elementos en una lista
    se separan con comas.

    Ejemplo:
"""

bicycles = ['trek', 'cannondale', 'redline', 'giant']
print(bicycles, type(bicycles))

print(bicycles[-1].title())

"""
Para el ultimo elemento de la lista [-1], antepenúltimo [-2] y asi
"""

"""
    El método append() agrega elementos al final de una lista
"""
# Crear una lista vacia y luego agregar elementos
cars = []
print("Lista de carros: ", cars)
cars.append("bmw")
print("Lista de carros: ", cars)
cars.append("audi")
print("Lista de carros: ", cars)
cars.append("toyota")
print("Lista de carros: ", cars)

# Agregar elementos en una posicion especifica
motorcycles = ["honda", "yamaha", "suzuki"]
print("Lista de motocicletas: ", motorcycles)
motorcycles.insert(1, "ducati")
print("Lista de motocicletas: ", motorcycles)

# eliminar un elemento usando el metodo pop()
print("lista original de motocicletas: ", motorcycles)

cars = ["bmw", "toyota", "kia", "ford"]
cars.sort(reverse=True)
print(cars)

print (len(cars)) # cantidad de elementos en la lista

# built-in str() type() print() len()
# sorted()

fav_students = ["vitor", "gera", "josue", "oscar"]
print(fav_students)
fav_students.reverse()
print(fav_students)

sorted_students = sorted(fav_students)
print(sorted_students)
print (fav_students)

magicians = ["harry", "ron", "hermiore", "bazan", "el pepe", "ete sech"]
print(magicians[0], magicians[1], magicians[2])

"""
for     Iterable:
    actions
tab arriba (4 espacios)

    

"""

for magician in magicians:
    print(magician)
    print(magician.title())
    print("el de arriba es gay")
    print("\n")
    print("el de abajo es gay")
print ("adios mundo")

"""
    Python utiliza la identación para determinar cuando una linea de codigo esta conectada a la
    linea de codigo anterior

    Basicamente, se utilizan 4 espacios en blanco para obligarlos a escribbir codigo ordenado y estructurado
    


"""