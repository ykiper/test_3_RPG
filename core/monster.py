from random import choice
from game import Game


class Monster:
    def __init__(self, name, hp, type, speed, power, armor_rating):
        self.name = name
        self.hp = hp
        self.type = type
        self.speed = speed
        self.power = power
        self.armor_rating = armor_rating
        self.weapon = choice(["knife", "sword", "ax"])

    def speak(self):
        return

    def attack(self, player):
        dice_res = Game.roll_dice(20)
        if dice_res + self.speed > player.armor_rating:
            return "hit"
        else:
            return "miss"


