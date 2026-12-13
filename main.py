from character import Hero, Villain
from file_utils import get_random_from_file

hero_name = get_random_from_file(r"data/heroes (2).txt")
hero_weapon = get_random_from_file(r"data/weapons (2).txt")
villain_name = get_random_from_file(r"data/villains (2).txt")
villain_weapon = get_random_from_file(r"data/weapons (2).txt")


hero = Hero(hero_name, hero_weapon)
villain = Villain(villain_name, villain_weapon)

print("===Battle Start===")

print(f"{hero.name} / {hero.weapon} / {hero.hp} HP")
print(f"{villain.name} / {villain.weapon} / {villain.hp} HP")

round_number = 1

while hero.is_alive() and villain.is_alive():
    print(f"===Round {round_number}===")

    hero.attack(villain)

    if not villain.is_alive():
        break

    villain.attack(hero)

    round_number += 1

print("===Battle End===")

if hero.is_alive():
    print(f"{hero.name} saves the day")
else:
    print(f"{villain.name} - dark side wins")