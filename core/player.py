from random import randint, choice
from game import Game

class Player:
    def __init__(self, name):
        self.name = name
        self.hp = 50
        self.speed = randint(5, 10)
        self.power = randint(5, 10)
        self.rating_armor = randint(5, 15)
        self.profession = choice(["warrior", "healer"])
        if self.profession == "healer":
            self.hp += 10
        else:
            self.power += 2

    def speak(self):
        print(self.name, "speaks")

    def attack(self, monster):
        dice_res = Game.roll_dice(20)
        if dice_res + self.speed > monster.armor_rating:
            return "hit"
        else:
            return "miss"


