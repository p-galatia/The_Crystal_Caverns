import random
import sys

class player:
    def __init__(self, name, health, strength, armor):
        self.name = name
        self.health = health
        self.str_mod = strength
        self.armor = armor
        # Creating inventory for player
        self.inventory = []
        self.equipped_weapon = None

    def equip_weapon(self, weapon_to_equip):
        for item in self.inventory:
            #if item is weapon_to_equip:
            if item.name == weapon_to_equip:
                self.equipped_weapon = item
                print(f"You've equipped {item.name}!")
            else:
                print("That item isn't in the inventory!")

    def add_item(self, item):
        self.inventory.append(item)

    def attack(self, target):
#        target.take_damage(self.str_mod + equipped_weapon.power)
        if self.equipped_weapon is None:
            target.take_damage(self.str_mod)
        else:
            target.take_damage(self.str_mod + self.equipped_weapon.power)

    def take_damage(self, damage):
        self.health -= damage

        if self.health <= 0:
            self.health = 0
            print(f"{self.name} has died! :(")
        else:
            print(f"{self.name} takes {damage} damage!")
            print(f"{self.name} has {self.health} remaining!")

    def list_items(self):
        print("Items in inventory:")
        for i in self.inventory:
            print(i.name)

class weapon:
    def __init__(self, weapon_name, power, str_mod, dex_mod, int_mod, wis_mod, cha_mod, con_mod):
        self.name = weapon_name
        self.power = power
        self.str_mod = str_mod
        self.dex_mod = dex_mod
        self.int_mod = int_mod
        self.wis_mod = wis_mod
        self.cha_mod = cha_mod
        self.con_mod = con_mod


class item_object:
    def __init__(self, name, item_value, benefit, benefit_value):
        self.name = name
        self.item_value = item_value
        self.benefit = benefit
        self.benefit_value = benefit_value


if __name__ == '__main__':
    enemy_turn = 0

    axe = weapon("Bronze Axe", 6, 0,0,0,0,0,0)

    new_player_name = input("What is your character's name?\n")

    p1 = player(new_player_name, 100, 5, 12)

    p2 = player("Orc", 100, 4, 16)

    print(f"{p1.name} begins the game with {p1.health} total health!")

    p1.add_item(axe)

    while p1.health > 0 and p2.health > 0:

        action_to_do = input("What do you do?\n1. Attack\n2. List items\n3. Equip weapon\n99. End fight\n")
        if action_to_do == "1":
            enemy_turn = 1
            print(f"Rolling D20 against {p2.name}'s AC:")
            dice_result = random.randint(1, 20)

            if p1.str_mod + dice_result > p2.armor:
                print("The hit succeeds!")
                p1.attack(p2)
            else:
                print("The hit fails!")

        elif action_to_do == "2":
            p1.list_items()

        elif action_to_do == "3":
            enemy_turn = 1
            wep_to_equip = input("What weapon do you want to equip?\n")
            p1.equip_weapon(wep_to_equip)

        elif action_to_do == "99":
            sys.exit()

        else:
            print("That is not a valid action!")

        # Enemy attacks if player has attacked or equipped a weapon
        if enemy_turn == 1:
            print(f"Rolling D20 against {p1.name}'s AC:")
            dice_result = random.randint(1, 20)

            if p2.str_mod + dice_result > p1.armor:
                print("The hit succeeds!")
                p2.attack(p1)
            else:
                print("The hit fails!")

            enemy_turn = 0