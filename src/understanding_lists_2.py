"""
    Slicing a list
"""

players = ['charles', 'martina', 'florence', 'eli']
print("Lista original", players)
print("Slicing", players[0:3])  # primeros 3 elementos

print("Slice", players[1:4])
print("Slice", players[:4])
print("Slice", players[2:])
print("Slice", players[-3:])

# Slicing en un for
players = ['charles', 'martina', 'florence', 'eli']
print("Aqui los primeros 3 jugadores:")
for player in players[:3]:
    print(player.title())

## Copiando una lista
players = ['charles', 'martina', 'florence', 'eli']
# player_2 = players <- ERROR así no se copia una lista

players_2 = players[:] # copia correcta

# Otra manera
players_2 = list(players)

# Otra
players_3 = players.copy()

print("-----------------------------------------")

cars = ["bwm", "toyota", "volkswagen", "porsche"]
print(cars)
cars[0]="bmw"
cars[3]="porsche"
print(cars)