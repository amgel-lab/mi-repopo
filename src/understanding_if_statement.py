cars = ["audi", "bmw", "volvo", "tesla", "toyota"]

for car in cars:
    if car == "bmw" or car == "tesla":
        print(car.upper())
    else:
        print(car.lower())

# El condicional es el corazón de un if

# Ejemplos de condicionales

# Condicional True
car_1 = "bmw"
print("Condicional True: ", car_1 == "bmw")  # True

# Condicional False
car_2 = "Audi"
print("Condicional False: ", car_2 == "audi")  # False

car_3 = "Audi"
print(car_3.lower() == "audi")

# Condicional != Para determinar desigualdad
requested_toppin = "mushrooms"
if requested_toppin != "anchovies":
    print("Hold the anchovies!")

# Comparaciones numéricas

age = 18
print(age==18) # True

answer = 17
if answer != 42: # True
    print("Esa no es la respuesta correcta")

age = 19
print(age<21) #True
print(age<=21) # True
print(age>=21) # False

# Condicionales multiples
age_0 = 22
age_1 = 18

print(age_0>=21 and age_1>21)

# Operacion lógica and
print(age_0>=21 and age_1>21) 
print(age_0>=21 and age_1>18) # True

age_0 = 22
age_1 = 18
# operacion lógica or
print(age_0>=22 or age_1>21) # True
print(age_0>=23 or age_1>21) # False

# Preguntarme si un valor esta en una lista
cars = ["micro", "vocho", "tsuru"]
print("vocho" in cars) # True
print("chevy" in cars) # False
# Preguntarnos si un valor no esta en una lista
alumnos = ["victor", "ana", "maiki"]
user = "josue"

print(user not in alumnos) # True
print("maiki" not in alumnos) # False

# Datos booleanos
game_active = True
can_edit = False