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
        self.sameDice = False
        self.jailed = False
        self.jailFreeCards = 0
        self.jailCount = 0
        self.bankrupt = False
        self.tradeCushion = 3 #Jaka si averze k riziku
        self.buyHouseCushion = -500 #Jaka si averze k riziku

    def move(self, jailCount):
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
                    print(f"Player {self.number} received {card["amount"]} money and has {self.money} money left.")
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
                    print(f"Player {self.number} received {card["amount"]} money and has {self.money} money left.")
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
        brown, lightBlue, pink, orange, red, yellow, green, darkBlue = 0, 0, 0, 0, 0, 0, 0, 0

        for i in range(40):
            if(i in map.BuildingsData and tiles[i].owner == self and tiles[i].group == "Brown"): brown += 1
            if(i in map.BuildingsData and tiles[i].owner == self and tiles[i].group == "Light Blue"): lightBlue += 1
            if(i in map.BuildingsData and tiles[i].owner == self and tiles[i].group == "Pink"): pink += 1
            if(i in map.BuildingsData and tiles[i].owner == self and tiles[i].group == "Orange"): orange += 1
            if(i in map.BuildingsData and tiles[i].owner == self and tiles[i].group == "Red"): red += 1
            if(i in map.BuildingsData and tiles[i].owner == self and tiles[i].group == "Yellow"): yellow += 1
            if(i in map.BuildingsData and tiles[i].owner == self and tiles[i].group == "Green"): green += 1
            if(i in map.BuildingsData and tiles[i].owner == self and tiles[i].group == "Dark Blue"): darkBlue += 1

        total_brown = sum(1 for data in map.BuildingsData.values() if data.get("group") == "Brown")
        total_lightBlue = sum(1 for data in map.BuildingsData.values() if data.get("group") == "Light Blue")
        total_pink = sum(1 for data in map.BuildingsData.values() if data.get("group") == "Pink")
        total_orange = sum(1 for data in map.BuildingsData.values() if data.get("group") == "Orange")
        total_red = sum(1 for data in map.BuildingsData.values() if data.get("group") == "Red")
        total_yellow = sum(1 for data in map.BuildingsData.values() if data.get("group") == "Yellow")
        total_green = sum(1 for data in map.BuildingsData.values() if data.get("group") == "Green")
        total_darkBlue = sum(1 for data in map.BuildingsData.values() if data.get("group") == "Dark Blue")

        if(brown + 1 == total_brown): 
            for i in range(40):
                if(i in map.BuildingsData and tiles[i].group == "Brown" and tiles[i].owner != self and tiles[i].owner != None):
                    tradePremium = random.randint(3, 10)
                    if(self.money >= map.BuildingsData[i]["price"] * tradePremium*self.tradeCushion):
                        self.money -= map.BuildingsData[i]["price"] * tradePremium
                        tiles[i].owner.money += map.BuildingsData[i]["price"] * tradePremium
                        tiles[i].changeOwner(self)

                        monopolisable = True
                        for j in range(40):
                            if(j in map.BuildingsData and map.BuildingsData[j]["group"] == "Brown"):
                                if tiles[j].owner != self:
                                    monopolisable = False
                                    break #Nekdo cizi ma stejnou barvu, neni monopoly
                        if(monopolisable):
                            for k in range(40):
                                if(k in map.BuildingsData and tiles[k].group == "Brown" and tiles[k].owner == self):
                                    tiles[k].monopoly = True
                            
                            print(f"Player {self.number} completed a monopoly on Brown!")

                        print(f"Player {self.number} traded for {map.BuildingsData[i]['name']} and has {self.money} money left.")

        if(lightBlue + 1 == total_lightBlue): 
                    for i in range(40):
                        if(i in map.BuildingsData and tiles[i].group == "Light Blue" and tiles[i].owner != self and tiles[i].owner != None):
                            tradePremium = random.randint(3, 10)
                            if(self.money >= map.BuildingsData[i]["price"] * tradePremium*self.tradeCushion):
                                self.money -= map.BuildingsData[i]["price"] * tradePremium
                                tiles[i].owner.money += map.BuildingsData[i]["price"] * tradePremium
                                tiles[i].changeOwner(self)
                                monopolisable = True
                                for j in range(40):
                                    if(j in map.BuildingsData and map.BuildingsData[j]["group"] == "Light Blue"):
                                        if tiles[j].owner != self:
                                            monopolisable = False
                                            break #Nekdo cizi ma stejnou barvu, neni monopoly
                                if(monopolisable):
                                    for k in range(40):
                                        if(k in map.BuildingsData and tiles[k].group == "Light Blue" and tiles[k].owner == self):
                                            tiles[k].monopoly = True
                                    
                                    print(f"Player {self.number} completed a monopoly on Light Blue!")
                                print(f"Player {self.number} traded for {map.BuildingsData[i]['name']} and has {self.money} money left.")

        if(pink + 1 == total_pink): 
                    for i in range(40):
                        if(i in map.BuildingsData and tiles[i].group == "Pink" and tiles[i].owner != self and tiles[i].owner != None):
                            tradePremium = random.randint(3, 10)
                            if(self.money >= map.BuildingsData[i]["price"] * tradePremium*self.tradeCushion):
                                self.money -= map.BuildingsData[i]["price"] * tradePremium
                                tiles[i].owner.money += map.BuildingsData[i]["price"] * tradePremium
                                tiles[i].changeOwner(self)
                                monopolisable = True
                                for j in range(40):
                                    if(j in map.BuildingsData and map.BuildingsData[j]["group"] == "Pink"):
                                        if tiles[j].owner != self:
                                            monopolisable = False
                                            break #Nekdo cizi ma stejnou barvu, neni monopoly
                                if(monopolisable):
                                    for k in range(40):
                                        if(k in map.BuildingsData and tiles[k].group == "Pink" and tiles[k].owner == self):
                                            tiles[k].monopoly = True
                                    
                                    print(f"Player {self.number} completed a monopoly on Pink!")
                                print(f"Player {self.number} traded for {map.BuildingsData[i]['name']} and has {self.money} money left.")

        if(orange + 1 == total_orange):
                    for i in range(40):
                        if(i in map.BuildingsData and tiles[i].group == "Orange" and tiles[i].owner != self and tiles[i].owner != None):
                            tradePremium = random.randint(3, 10)
                            if(self.money >= map.BuildingsData[i]["price"] * tradePremium*self.tradeCushion):
                                self.money -= map.BuildingsData[i]["price"] * tradePremium
                                tiles[i].owner.money += map.BuildingsData[i]["price"] * tradePremium
                                tiles[i].changeOwner(self)
                                monopolisable = True
                                for j in range(40):
                                    if(j in map.BuildingsData and map.BuildingsData[j]["group"] == "Orange"):
                                        if tiles[j].owner != self:
                                            monopolisable = False
                                            break #Nekdo cizi ma stejnou barvu, neni monopoly
                                if(monopolisable):
                                    for k in range(40):
                                        if(k in map.BuildingsData and tiles[k].group == "Orange" and tiles[k].owner == self):
                                            tiles[k].monopoly = True
                                    
                                    print(f"Player {self.number} completed a monopoly on Orange!")
                                print(f"Player {self.number} traded for {map.BuildingsData[i]['name']} and has {self.money} money left.")

        if(red + 1 == total_red):
                    for i in range(40):
                        if(i in map.BuildingsData and tiles[i].group == "Red" and tiles[i].owner != self and tiles[i].owner != None):
                            tradePremium = random.randint(3, 10)
                            if(self.money >= map.BuildingsData[i]["price"] * tradePremium*self.tradeCushion):
                                self.money -= map.BuildingsData[i]["price"] * tradePremium
                                tiles[i].owner.money += map.BuildingsData[i]["price"] * tradePremium
                                tiles[i].changeOwner(self)
                                monopolisable = True
                                for j in range(40):
                                    if(j in map.BuildingsData and map.BuildingsData[j]["group"] == "Red"):
                                        if tiles[j].owner != self:
                                            monopolisable = False
                                            break #Nekdo cizi ma stejnou barvu, neni monopoly
                                if(monopolisable):
                                    for k in range(40):
                                        if(k in map.BuildingsData and tiles[k].group == "Red" and tiles[k].owner == self):
                                            tiles[k].monopoly = True
                                    
                                    print(f"Player {self.number} completed a monopoly on Red!")
                                print(f"Player {self.number} traded for {map.BuildingsData[i]['name']} and has {self.money} money left.")

        if(yellow + 1 == total_yellow):
                    for i in range(40):
                        if(i in map.BuildingsData and tiles[i].group == "Yellow" and tiles[i].owner != self and tiles[i].owner != None):
                            tradePremium = random.randint(3, 10)
                            if(self.money >= map.BuildingsData[i]["price"] * tradePremium*self.tradeCushion):
                                self.money -= map.BuildingsData[i]["price"] * tradePremium
                                tiles[i].owner.money += map.BuildingsData[i]["price"] * tradePremium
                                tiles[i].changeOwner(self)
                                monopolisable = True
                                for j in range(40):
                                    if(j in map.BuildingsData and map.BuildingsData[j]["group"] == "Yellow"):
                                        if tiles[j].owner != self:
                                            monopolisable = False
                                            break #Nekdo cizi ma stejnou barvu, neni monopoly
                                if(monopolisable):
                                    for k in range(40):
                                        if(k in map.BuildingsData and tiles[k].group == "Yellow" and tiles[k].owner == self):
                                            tiles[k].monopoly = True
                                    
                                    print(f"Player {self.number} completed a monopoly on Yellow!")
                                print(f"Player {self.number} traded for {map.BuildingsData[i]['name']} and has {self.money} money left.")

        if(green + 1 == total_green):
                    for i in range(40):
                        if(i in map.BuildingsData and tiles[i].group == "Green" and tiles[i].owner != self and tiles[i].owner != None):
                            tradePremium = random.randint(3, 10)
                            if(self.money >= map.BuildingsData[i]["price"] * tradePremium*self.tradeCushion):
                                self.money -= map.BuildingsData[i]["price"] * tradePremium
                                tiles[i].owner.money += map.BuildingsData[i]["price"] * tradePremium
                                tiles[i].changeOwner(self)
                                monopolisable = True
                                for j in range(40):
                                    if(j in map.BuildingsData and map.BuildingsData[j]["group"] == "Green"):
                                        if tiles[j].owner != self:
                                            monopolisable = False
                                            break #Nekdo cizi ma stejnou barvu, neni monopoly
                                if(monopolisable):
                                    for k in range(40):
                                        if(k in map.BuildingsData and tiles[k].group == "Green" and tiles[k].owner == self):
                                            tiles[k].monopoly = True
                                    
                                    print(f"Player {self.number} completed a monopoly on Green!")
                                print(f"Player {self.number} traded for {map.BuildingsData[i]['name']} and has {self.money} money left.")

        if(darkBlue + 1 == total_darkBlue):
                    for i in range(40):
                        if(i in map.BuildingsData and tiles[i].group == "Dark Blue" and tiles[i].owner != self and tiles[i].owner != None):
                            tradePremium = random.randint(3, 10)
                            if(self.money >= map.BuildingsData[i]["price"] * tradePremium*self.tradeCushion):
                                self.money -= map.BuildingsData[i]["price"] * tradePremium
                                tiles[i].owner.money += map.BuildingsData[i]["price"] * tradePremium
                                tiles[i].changeOwner(self)
                                monopolisable = True
                                for j in range(40):
                                    if(j in map.BuildingsData and map.BuildingsData[j]["group"] == "Dark Blue"):
                                        if tiles[j].owner != self:
                                            monopolisable = False
                                            break #Nekdo cizi ma stejnou barvu, neni monopoly
                                if(monopolisable):
                                    for k in range(40):
                                        if(k in map.BuildingsData and tiles[k].group == "Dark Blue" and tiles[k].owner == self):
                                            tiles[k].monopoly = True
                                    
                                    print(f"Player {self.number} completed a monopoly on Dark Blue!")
                                print(f"Player {self.number} traded for {map.BuildingsData[i]['name']} and has {self.money} money left.")
            
        
    def sell(self, tiles):
        for i in range(40):
            if(i in map.BuildingsData and tiles[i].owner == self):
                self.money += map.BuildingsData[i]["price"] // 2
                tiles[i].owner = None
                tiles[i].monopoly = False
                tiles[i].level = 0
                print(f"Player {self.number} sold {map.BuildingsData[i]['name']} for {map.BuildingsData[i]['price'] // 2} and has {self.money} money left.")
            if(self.money >= 0):
                return 0
        if(self.money<0):
            self.bankrupt = True    
            self.money = -1  

    def checkBankruptcy(self, tiles):
        if(self.money <0):
            self.sell(tiles)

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
        self.monopoly = False

    def changeOwner(self, newOwner):
        self.owner = newOwner

class ActionTile(Tile):
    def __init__(self,number, name, actionType, amount):
        super().__init__(number, name)
        self.actionType = actionType
        self.amount = amount

