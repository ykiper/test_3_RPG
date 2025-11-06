from core.player import Player
from random import choice, randint
from core.monster import Monster
from core.orc import Orc
from core.goblin import Goblin

class Game:

    def show_menu(self):
        inp = input("typ 1 for battle, 2 for exit")
        if inp == "1":
            exit()
    def create_player(self):
        player_name = input("Enter the name of the player: ")
        player = Player(player_name)
        return player

    def choose_random_monster(self):
        monster = choice(["goblin", "orc"])
        return monster

    def choose_first_attacker(self, player, monster):
        player_val = Game.roll_dice(6)
        monster_val = Game.roll_dice(6)
        if player_val + player.speed >= monster_val + monster.speed:
            return player
        else:
            return monster

    def calculate_damage(self, attacker, defender):
        damage_val = Game.roll_dice(6) + attacker.power
        double_dict = {"knife": 0.5, "sword": 1, "ox": 1.5}
        if attacker.isinstance(Monster):
            damage_val * attacker.weapon
        defender.hp -= damage_val
    def battle(self, player, monster):
        return

    def start(self):
        self.show_menu()
        player = self.create_player()
        monster_typ = self.choose_random_monster()
        if monster_typ == "orc":
            monster = Orc("dudu", "orc")
        else:
            monster = Goblin("bob", "goblin")
        attacker = self.choose_first_attacker(player, monster)
        while True:
            monster = self.choose_random_monster()



    @staticmethod
    def roll_dice(sides):
        if sides == 6:
            return randint(1, 6)
        else:
            return randint(1, 20)

