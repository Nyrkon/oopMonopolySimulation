#models.py
#Vojtech Mudra 8.11.2026

#oopMonopolySimulation

#Imports
import random
import map
import cards

#Define Agent class
class Agent:

    def __init__(self, number, money):
        self.number = number
        self.position = 0
        self.money = money
        self.step = 0

    def move(self):
        self.step = random.randint(1, 6) + random.randint(1, 6)
        if self.position + self.step >= 40:
            self.position = (self.position + self.step) % 40
            self.money += 200  # Collect $200 for passing GO
        else:
            self.position = self.position + self.step        

    def buy(self, currentTile):
        if(self.position in map.BuildingsData and self.money >= map.BuildingsData[self.position]["price"] and currentTile.owner == None):
            currentTile.changeOwner(self)
            self.money -= map.BuildingsData[self.position]["price"]
            print(f"Player {self.number} bought {map.BuildingsData[self.position]['name']} for {map.BuildingsData[self.position]['price']} and has {self.money} money left.")
        else:
            pass

    def payRent(self, currentTile,tile):
        if(self.position in map.BuildingsData and currentTile.owner != None and currentTile.owner != self and currentTile.mortgage == False):
            #Tady bude muset byt podminka na zbankrovovani hrace
            if(currentTile.group != "Railroad" and currentTile.group != "Utility"):
                self.money -= currentTile.rent[currentTile.level]
                currentTile.owner.money += currentTile.rent[currentTile.level]
                print(f"Player {self.number} paid {currentTile.rent[currentTile.level]} rent for {currentTile.name} to {currentTile.owner.number} and has {self.money} money left.")
            elif(currentTile.group == "Railroad"):
                pozice = [5, 15, 25, 35]
                pocetVlastnenychZeleznic = 0
                for i in range(len(pozice)):
                    if(tile[pozice[i]].owner == currentTile.owner):
                        pocetVlastnenychZeleznic += 1
                self.money -= currentTile.rent[pocetVlastnenychZeleznic - 1]
                currentTile.owner.money += currentTile.rent[pocetVlastnenychZeleznic - 1]
                print(f"Player {self.number} paid {currentTile.rent[pocetVlastnenychZeleznic - 1]} rent for {currentTile.name} to {currentTile.owner.number} and has {self.money} money left.")
            elif(currentTile.group == "Utility"):
                if(tile[12].owner == tile[28].owner):
                    self.money -= self.step * map.BuildingsData[self.position]["rent_multipliers"][1]
                    print(f"Player {self.number} paid {self.step * map.BuildingsData[self.position]['rent_multipliers'][1]} rent for {currentTile.name} to {currentTile.owner.number} and has {self.money} money left.")
                else:
                    self.money -= self.step * map.BuildingsData[self.position]["rent_multipliers"][0]
                    print(f"Player {self.number} paid {self.step * map.BuildingsData[self.position]['rent_multipliers'][0]} rent for {currentTile.name} to {currentTile.owner.number} and has {self.money} money left.")
                
        else:
            pass

    def drawCard(self, currentTile):
        if(self.position in map.ActionTiles):
            if(currentTile.name == "Community Chest"):
                print(f"Player {self.number} drew a Community Chest card.")
                card = cards.ComunityChestCards[random.randint(0, len(cards.ComunityChestCards) - 1)]
                if(card["action"] == "money"):
                    #Tady bude muset byt podminka na zbankrovovani hrace
                    self.money += card["amount"]
                    print(f"Player {self.number} received {card["amount"]} money and has {self.money} money left.")
                if(card["action"] == "jail"):
                    self.position = card["target"]
                    print(f"Player {self.number} went to jail and is now at position {self.position}.")
                if(card["action"] == "move_exact"):
                    self.position = card["target"]
                    self.money += 200
                    print(f"Player {self.number} moved to position {self.position} and has {self.money} money left.")

            if(currentTile.name == "Chance"):
                card = cards.ChanceCards[random.randint(0, len(cards.ChanceCards) - 1)]
                print(f"Player {self.number} drew a Chance card.")
                if(card["action"] == "money"):
                    #Tady bude muset byt podminka na zbankrovovani hrace
                    self.money += card["amount"]
                    print(f"Player {self.number} received {card["amount"]} money and has {self.money} money left.")
                if(card["action"] == "jail"):
                    self.position = card["target"]
                    print(f"Player {self.number} went to jail and is now at position {self.position}.")
                if(card["action"] == "move_exact"):
                    if(self.position>card["target"]):
                        self.money += 200
                    self.position = card["target"]    
                    print(f"Player {self.number} moved to position {self.position} and has {self.money} money left.")
                pass
        else:    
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

    def __init__(self, number, name, price, rent, group):
        super().__init__(number, name)
        self.owner = None
        self.mortgage = False
        self.price = price
        self.rent = rent
        self.group = group
        self.level = 0

    def changeOwner(self, newOwner):
        self.owner = newOwner

class ActionTile(Tile):
    def __init__(self,number, name, actionType, amount):
        super().__init__(number, name)
        self.actionType = actionType
        self.amount = amount

