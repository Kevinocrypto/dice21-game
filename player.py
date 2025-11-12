# player.py
import random

class Player:
    def __init__(self, name):
        self.name = name
        self.score = 0
        self.wins = 0

    def roll(self):
        roll = random.randint(1, 6)
        self.score += roll
        return roll

    def reset(self):
        self.score = 0

    def is_bust(self):
        return self.score > 21
