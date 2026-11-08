#models.py
#Vojtech Mudra 8.11.2026

#oopMonopolySimulation

#Imports
import random

#Define Agent class
class Agent:

    def __init__(self, number, money):
        self.number = number
        self.position = 0
        self.money = money

    def move(self):
        step = random.randint(1, 6) + random.randint(1, 6)
        if self.position + step >= 40:
            self.position = (self.position + step) % 40
            self.money += 200  # Collect $200 for passing GO
        else:
            self.position = self.position + step
        

    def buy():
        pass

    def sell():
        pass

    def payRent():
        pass

    def bankrupt():
        pass

    def drawCard():
        pass

#Define Tile class
class Tile:
    
    def __init__(self, number, name):
        self.number = number
        self.name = name


#Define Building class
class Building(Tile):

    def __init__(self, number, name, price, rent, color, level):
        super().__init__(number, name)
        self.owner = None
        self.mortgage = False
        self.price = price
        self.rent = rent
        self.color = color
        self.level = level

    def changeOwner(self, newOwner):
        self.owner = newOwner

class ActionTile(Tile):
    def __init__(self,number, name, actionType, amount):
        super().__init__(number, name)
        self.actionType = actionType
        self.amount = amount

    def comunityChestAmount(self):
        pass

