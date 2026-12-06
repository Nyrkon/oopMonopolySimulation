#tests.py
#Vojtech Mudra 6.12.2026

#oopMonopolySimulation

#Imports
import models
from models import Agent, Tile
import map

tiles = []
#Generate map
for i in range(40):
    if(i in map.BuildingsData):
        tile = models.Building(i, map.BuildingsData[i]["name"], map.BuildingsData[i]["price"], map.BuildingsData[i].get("rent", []), map.BuildingsData[i]["group"])
    else:
        tile = models.ActionTile(i, map.ActionTiles[i]["name"], map.ActionTiles[i]["action"], map.ActionTiles[i]["amount"])
    #print(f"Tile {tile.number} is named {tile.name}.")
    tiles.append(tile)

def testNewPlayer():
    player = Agent(0, 1500, 0, 0)

    assert player.number == 0
    assert player.money == 1500
    assert player.position == 0
    assert player.bankrupt == False

def testPayRent():
    player1 = Agent(0, 1500, 0, 0)
    player2 = Agent(1, 1500, 0, 0)
    i = 1
    tile = tiles[i]  
    tile.owner = player2
    tile.level = 0

    player1.position = i
    player1.payRent(tile, tiles)

    assert player1.money == 1498
    assert player2.money == 1502

def testTrade():
    player1 = Agent(0, 1500, 0, 0)
    player2 = Agent(0, 1500, 0, 0)
    i = 9
    tile = tiles[i]
    tiles[6].owner = player1
    tiles[8].owner = player1
    tiles[9].owner = player2  
    tile.level = 0

    player1.trade(tiles)

    assert tile.owner == player1
    assert player1.money <= 1500 - tile.price
    assert player2.money >= 1500 + tile.price


def testBuy():
    player = Agent(0, 1500, 0, 0)
    i = 19
    tile = tiles[i]   

    player.position = i
    player.buy(tile, tiles)

    assert tile.owner == player
    assert player.money == 1300 

def testBankruptcy():
    player = Agent(0, -100, 0, 0)

    player.checkBankruptcy(tiles)

    assert player.bankrupt == True
    assert player.money == -1

if __name__ == "__main__":
    testNewPlayer()
    testPayRent()
    testTrade()
    testBuy()
    testBankruptcy()
    print("Všechny testy prošly.")
