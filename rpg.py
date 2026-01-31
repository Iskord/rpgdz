import random

hero_hp = 30
hero_max_hp = 30
hero_attack = 6
potions = 2
wins = 0

print("Ласкаво просимо в RPG!")
name = input("Введи ім'я героя: ")
print("Герой", name, "починає пригоду!\n")

while wins < 2 and hero_hp > 0:
    monster_hp = random.randint(15, 25)
    monster_attack = random.randint(3, 6)

    print("\nЗ'явився новий монстр!")
    
    while monster_hp > 0 and hero_hp > 0:
        print("\n==============================")
        print("Твоє HP:", hero_hp, "/", hero_max_hp)
        print("HP монстра:", monster_hp)
        print("Зілля:", potions)
        print("1 — Атакувати")
        print("2 — Випити зілля")
        print("3 — Втекти")

        choice = input("Твій вибір: ")

        if choice == "1":
            damage = random.randint(1, hero_attack)
            if damage == hero_attack:
                print("Критичний удар!")
                damage += 2 
            monster_hp -= damage
            print("Ти наніс", damage, "урону монстру")

        elif choice == "2":
            if potions > 0:
                heal = random.randint(5, 10)
                hero_hp += heal
                if hero_hp > hero_max_hp:
                    hero_hp = hero_max_hp
                potions -= 1
                print("Ти відновив", heal, "HP")
            else:
                print("Немає зілля!")

        elif choice == "3":
            print("Ти втік!")
            hero_hp = 0
            break

        else:
            print("Невірний вибір")

        if monster_hp > 0:
            monster_damage = random.randint(1, monster_attack)
            hero_hp -= monster_damage
            print("Монстр вдарив на", monster_damage)

    if monster_hp <= 0:
        wins += 1
        print("\nМонстр переможений! Перемог:", wins)
        bonus = random.choice(["potion", "hp", "none"])
        if bonus == "potion":
            potions += 1
            print("Ти знайшов зілля! Тепер у тебе:", potions)
        elif bonus == "hp":
            bonus_hp = random.randint(3, 8)
            hero_hp += bonus_hp
            if hero_hp > hero_max_hp:
                hero_hp = hero_max_hp
            print("Ти відновив", bonus_hp, "HP після бою!")

print("\n==============================")
if hero_hp <= 0:
    print("Гра закінчена. Ти програв.")
else:
    print("Вітаю!", name, "ти переміг усіх монстрів!")
