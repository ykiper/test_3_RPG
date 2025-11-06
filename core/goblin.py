import monster
from random import randint, choice



class Goblin(monster):
    def __init__(self, name, type):
        super().__init__(name, 20, type, randint(5, 10), randint(5, 10), 1)

    def speak(self):
        print(f"The orc {self.name} is furious!")

