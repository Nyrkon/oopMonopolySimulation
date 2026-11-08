#models.py
#Vojtech Mudra 8.11.2026

#oopMonopolySimulation

#Imports
import random
import map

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

    def buy(self, currentTile):
        if(self.position in map.BuildingsData and self.money >= map.BuildingsData[self.position]["price"] and currentTile.owner == None):
            currentTile.changeOwner(self)
            self.money -= map.BuildingsData[self.position]["price"]
            print(f"Player {self.number} bought {map.BuildingsData[self.position]['name']} for {map.BuildingsData[self.position]['price']} and has {self.money} money left.")
        else:
            pass
            

    def sell():
        pass

    def payRent(self, currentTile):
        if(self.position in map.BuildingsData and currentTile.owner != None and currentTile.owner != self.number and currentTile.mortgage == False):
            #Tady bude muset byt podminka na zbankrovovani hrace
            self.money -= map.BuildingsData[self.position]["rent"][currentTile.level]
            currentTile.owner.money += map.BuildingsData[self.position]["rent"][currentTile.level]
            print(f"Player {self.number} paid {map.BuildingsData[self.position]['rent'][currentTile.level]} rent for {map.BuildingsData[self.position]['name']} to {currentTile.owner.number} and has {self.money} money left.")
        else:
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

    def __init__(self, number, name, price, rent, color):
        super().__init__(number, name)
        self.owner = None
        self.mortgage = False
        self.price = price
        self.rent = rent
        self.color = color
        self.level = 0

    def changeOwner(self, newOwner):
        self.owner = newOwner

class ActionTile(Tile):
    def __init__(self,number, name, actionType, amount):
        super().__init__(number, name)
        self.actionType = actionType
        self.amount = amount

    def comunityChestAmount(self):
        pass

