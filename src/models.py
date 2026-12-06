#models.py
#Vojtech Mudra 8.11.2026

#oopMonopolySimulation

#Imports
from collections import Counter
import random
import map
import cards

#Define Agent class
#Abstract class
class Agent:

    def __init__(self, number, money,tradeCushion,buyHouseCushion):
        self.number = number
        self.position = 0
        self.money = money
        self.step = 0
        self.sameDice = False
        self.jailed = False
        self.jailFreeCards = 0
        self.jailCount = 0
        self.bankrupt = False
        self.tradeCushion = tradeCushion #Jaka si averze k riziku
        self.buyHouseCushion = buyHouseCushion #Jaka si averze k riziku

    def move(self, jailCount):
        self.sameDice = False
        if(jailCount == 1):
            self.position = 10
            self.jailed = True
            self.jailCount = 0
        else:
            if(not self.jailed):
                dice1 = random.randint(1, 6)
                dice2 = random.randint(1, 6)
                self.sameDice = dice1 == dice2
                self.step = dice1 + dice2
                if self.position + self.step >= 40:
                    self.position = (self.position + self.step) % 40
                    self.money += 200  # Collect $200 for passing GO
                else:
                    self.position = self.position + self.step
            else:
                if(self.jailFreeCards > 0):
                    self.jailFreeCards -= 1
                    self.jailed = False
                    dice1 = random.randint(1, 6)
                    dice2 = random.randint(1, 6)
                    self.step = dice1 + dice2
                    if self.position + self.step >= 40:
                        self.position = (self.position + self.step) % 40
                        self.money += 200  # Collect $200 for passing GO
                    else:
                        self.position = self.position + self.step
                elif(self.money >= 50):
                    self.money -= 50
                    self.jailed = False
                else:
                    dice1 = random.randint(1, 6)
                    dice2 = random.randint(1, 6)
                    if dice1 == dice2:
                        self.jailed = False
                        self.step = dice1 + dice2
                        if self.position + self.step >= 40:
                            self.position = (self.position + self.step) % 40
                            self.money += 200  # Collect $200 for passing GO
                        else:
                            self.position = self.position + self.step

    def buy(self, currentTile, tiles):
        if(self.position in map.BuildingsData and self.money+self.buyHouseCushion >= map.BuildingsData[self.position]["price"] and currentTile.owner == None):
            currentTile.changeOwner(self)
            self.money -= map.BuildingsData[self.position]["price"]

            monopolisable = True
            for i in range(40):
                if(i in map.BuildingsData and map.BuildingsData[i]["group"] == currentTile.group):
                    if tiles[i].owner != self:
                        monopolisable = False
                        break #Nekdo cizi ma stejnou barvu, neni monopol
        
            if(monopolisable):
                for j in range(40):
                    if(j in map.BuildingsData and tiles[j].group == currentTile.group and tiles[j].owner == self):
                        tiles[j].monopoly = True
                
                print(f"Player {self.number} completed a monopoly on {currentTile.group}!")
                    
            print(f"Player {self.number} bought {map.BuildingsData[self.position]['name']} for {map.BuildingsData[self.position]['price']} and has {self.money} money left.")
        else:
            pass

    def payRent(self, currentTile,tile):
        if(self.position in map.BuildingsData and currentTile.owner != None and currentTile.owner != self and currentTile.mortgage == False):
            #Tady bude muset byt podminka na zbankrovovani hrace
            if(currentTile.group != "Railroad" and currentTile.group != "Utility"):
                if(currentTile.monopoly and currentTile.level == 0):
                    self.money -= currentTile.rent[0] * 2
                    currentTile.owner.money += currentTile.rent[0] * 2
                    print(f"Player {self.number} paid {currentTile.rent[0] * 2} rent for {currentTile.name} to {currentTile.owner.number} and has {self.money} money left.")
                else:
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
                    currentTile.owner.money += self.step * map.BuildingsData[self.position]["rent_multipliers"][1]
                    print(f"Player {self.number} paid {self.step * map.BuildingsData[self.position]['rent_multipliers'][1]} rent for {currentTile.name} to {currentTile.owner.number} and has {self.money} money left.")
                else:
                    self.money -= self.step * map.BuildingsData[self.position]["rent_multipliers"][0]
                    currentTile.owner.money += self.step * map.BuildingsData[self.position]["rent_multipliers"][0]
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
                    print(f"Player {self.number} received {card['amount']} money and has {self.money} money left.")
                if(card["action"] == "jail"):
                    self.position = card["target"]
                    self.jailed = True
                    self.jailCount = 0
                    print(f"Player {self.number} went to jail and is now at position {self.position}.")
                if(card["action"] == "move_exact"):
                    self.position = card["target"]
                    self.money += 200
                    print(f"Player {self.number} moved to position {self.position} and has {self.money} money left.")
                if(card["action"] == "jail_free"):
                    self.jailFreeCards += 1
                    print(f"Player {self.number} received a jail free card and has {self.jailFreeCards} jail free cards left.")
                pass

            if(currentTile.name == "Chance"):
                card = cards.ChanceCards[random.randint(0, len(cards.ChanceCards) - 1)]
                print(f"Player {self.number} drew a Chance card.")
                if(card["action"] == "money"):
                    #Tady bude muset byt podminka na zbankrovovani hrace
                    self.money += card["amount"]
                    print(f"Player {self.number} received {card['amount']} money and has {self.money} money left.")
                if(card["action"] == "jail"):
                    self.position = card["target"]
                    self.jailed = True
                    self.jailCount = 0
                    print(f"Player {self.number} went to jail and is now at position {self.position}.")
                if(card["action"] == "move_exact"):
                    if(self.position>card["target"]):
                        self.money += 200
                    self.position = card["target"]    
                    print(f"Player {self.number} moved to position {self.position} and has {self.money} money left.")
                if(card["action"] == "jail_free"):
                    self.jailFreeCards += 1
                    print(f"Player {self.number} received a jail free card and has {self.jailFreeCards} jail free cards left.")
                pass
        else:    
            pass

    def taxOrJail(self, currentTile):
        if(self.position in map.ActionTiles):
            if(map.ActionTiles[self.position]["action"] == "pay_tax"):
                self.money += map.ActionTiles[self.position]["amount"]
                print(f"Player {self.number} paid {map.ActionTiles[self.position]['amount']} tax and has {self.money} money left.")
            if(map.ActionTiles[self.position]["action"] == "go_to_jail"):
                self.position = 10
                self.jailCount = 0
                self.jailed = True
                print(f"Player {self.number} went to jail and is now at position {self.position}.")

    def buyHouse(self, tiles):
        for i in range(40):
            if(i in map.BuildingsData and tiles[i].owner == self and tiles[i].monopoly == True and tiles[i].level < 5 and i != 12 and i != 28 and i != 5 and i != 15 and i != 25 and i != 35):
                if(self.money+self.buyHouseCushion >= map.BuildingsData[i]["house_cost"]):
                    self.money -= map.BuildingsData[i]["house_cost"]
                    tiles[i].level += 1
                    print(f"Player {self.number} bought a house for {map.BuildingsData[i]['name']} and has {self.money} money left.")
        pass

    def trade(self, tiles):
        total = Counter(tile.group for tile in tiles if isinstance(tile, Building)) #Iterator
        owned = Counter(tile.group for tile in self.ownedBuildings(tiles))

        for group in total:
            if owned[group] + 1 == total[group]:        
                for tile in tiles:
                     if isinstance(tile, Building) and tile.group == group and tile.owner != self and tile.owner != None:
                        tradePremium = random.randint(3, 10)
                        if(self.money >= tile.price * tradePremium*self.tradeCushion):
                            self.money -= tile.price * tradePremium
                            tile.owner.money += tile.price * tradePremium
                            tile.changeOwner(self)

                            monopolisable = all(t.owner == self for t in tiles if isinstance(t, Building) and t.group == group)

                            if(monopolisable):
                                for t in tiles:
                                    if isinstance(t, Building) and t.group == group:
                                        t.monopoly = True
                                
                                print(f"Player {self.number} completed a monopoly on {group}!")

                            print(f"Player {self.number} traded for {tile.name} and has {self.money} money left.")

    def ownedBuildings(self, tiles):
        for tile in tiles:
            if isinstance(tile, Building) and tile.owner == self:
                yield tile
        
    def checkBankruptcy(self, tiles):
        for tile in self.ownedBuildings(tiles):
            if self.money >= 0:
                return

            while tile.level > 0 and self.money < 0:
                tile.level -= 1
                self.money += map.BuildingsData[tile.number]["house_cost"] // 2
                print(f"Player {self.number} sold house on {tile.name} and has {self.money} money left.")

            if self.money < 0:
                self.money += tile.price // 2
                tile.owner = None
                print(f"Player {self.number} sold {tile.name} for {tile.price // 2} and has {self.money} money left.")
                for t in tiles:
                    if isinstance(t, Building) and t.group == tile.group:
                        t.monopoly = False
                    
        if self.money < 0:
            self.bankrupt = True
            self.money = -1
            print(f"Player {self.number} is bankrupt.")

    #Abstract methods
    def mortgageProperty(self, tile):
        raise NotImplementedError
        
#Define Tile class
class Tile:
    
    def __init__(self, number, name):
        self.number = number
        self.name = name


#Define Building class
#Inherence
class Building(Tile):

    def __init__(self, number, name, price, rent, group):
        super().__init__(number, name)
        self.owner = None
        self.mortgage = False
        self.price = price
        self.rent = rent
        self.group = group
        self.level = 0
        self.monopoly = False

    def changeOwner(self, newOwner):
        self.owner = newOwner

#Inherence
class ActionTile(Tile):
    def __init__(self,number, name, actionType, amount):
        super().__init__(number, name)
        self.actionType = actionType
        self.amount = amount

