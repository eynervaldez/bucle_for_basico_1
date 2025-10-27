# Desafío: Bucle For Básico 1
#Eyner Valdez

#  Generador de niveles
print("Niveles del juego:")
for nivel in range(101):
    print(f"Nivel {nivel}")

# Potenciadores de energía (Múltiplos de 2)
print("\n Potenciadores de energía en posiciones:")
for posicion in range(2, 501, 2):
    print(posicion)

# Trampa de emojis
print("\n Trampa de emojis:")
for punto in range(1, 101):
    if punto % 10 == 0:
        print(f"{punto} ")  # Emoji para múltiplos de 10
    elif punto % 5 == 0:
        print(f"{punto} ")  # Emoji para múltiplos de 5

# Suma colosal
print("\n Suma colosal de bonus pares:")
suma_bonus = sum(range(0, 500001, 2))
print(f"Total de experiencia acumulada: {suma_bonus}")

# Retroceso temporal
print("\n Retroceso temporal:")
for año in range(2024, -1, -3):
    print(f"Año visitado: {año}")

# Contador dinámico
print("\n Contador dinámico:")
inicio = 3
fin = 10
salto = 2
for nivel in range(inicio, fin + 1):
    if nivel % salto == 0:
        print(f"Nivel {nivel}")
# Fin del código