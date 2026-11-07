#models.py
#Vojtech Mudra 8.11.2026

#oopMonopolySimulation

#Imports

#Define Agent class
class Agent:

    def __init__(self, number, money):
        self.number = number
        self.position = 0
        self.money = money

    def move():
        pass

    def buy():
        pass

    def sell():
        pass

    def bankrupt():
        pass

#Define Tile class
class Tile:
    
    def __init__(self, number, name):
        self.number = number
        self.name = name


#Define Building class
class Building(Tile):

    def __init__(self, price, rent):
        self.owner = None
        self.mortgage = False
        self.price = price
        self.rent = rent

    def changeOwner(self, newOwner):
        self.owner = newOwner

class ActionTile(Tile):
    pass

