arina romanova the best`

import time
import os
import questionary
from questionary import Style

custom_style = Style([
    ("qmark", "fg:#ff9d00 bold"),  # Знак вопроса перед заголовком (оранжевый)
    ("question", "fg:#ffffff bold"),  # Текст вопроса "CHOOSE YOUR HERO:"
    ("pointer", "fg:#ff0000 bold"),  # Стрелка-указатель 👉 (красная)
    (
        "highlighted",
        "fg:#00ff00 bold",
    ),  # Выбранный в данный момент пункт (ярко-зелёный)
    ("answer", "fg:#00ffff bold"),  # Итоговый ответ после нажатия Enter
    ("text", "fg:#888888"),  # Остальные неактивные пункты (серый)
])

def clear():
  os.system("cls" if os.name == "nt" else "clear")

start = input("========================\n     DUNGEON MASTER\n========================\n\n1. Start game\n2. Player profile\n3. Inventory\n4. Exit\n\nChoose: ")

while True:
    if start != "1" and start != "2" and start != "3" and start != "4":
        start = input("Please, enter 1, 2, 3 or 4: ")
    else: 
        clear()
        break

class Char:
    def __init__(self, name, hp, strength, armor):
        self.name = name
        self.hp = hp
        self.strength = strength
        self.armor = armor

    def attack(self, other):
        print(f"\n{self.name} attacked {other.name}!")
        other.hp = other.hp - (10 + self.strength - other.armor)
        print(f"{other.name}'s HP now: {other.hp}.\n")


if start == "1":
    text = "GAME STARTS NOW!"

    for char in text:
        print(char, end="", flush=True)
        time.sleep(0.1)
    time.sleep(3)
    clear()
    hero = questionary.select(
            "CHOOSE YOUR HERO:",
            choices=["WARRIOR", "ARCHER", "MAGE"],
            pointer="▶",
            style=custom_style,).ask()

ignat = Char("Ignat", 100, 10, 5)

justin = Char("Justin", 100, 9, 4)

