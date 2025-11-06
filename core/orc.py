import monster
from random import randint, choice



class Orc(monster):
    def __init__(self, name, type):
        super().__init__(name, 50, type, randint(0, 5), randint(10, 15), randint(2, 8))

    def speak(self):
        print(f"The goblin {self.name} is furious!")

