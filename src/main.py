#main.py
#Vojtech Mudra 8.11.2026

#oopMonopolySimulation

#Imports
import models
import map

#Generate game
players = []
tiles = []
playerNumbers = 4
startingMoney = 1500
roundLimit = 5

#Generate players
for i in range(playerNumbers):
    player = models.Agent(i, startingMoney)
    players.append(player)
    print(f"Player {player.number} has {player.money} money and is at position {player.position}.")

#Generate map
for i in range(40):
    if(i in map.BuildingsData):
        tile = models.Building(i, map.BuildingsData[i]["name"], map.BuildingsData[i]["price"], map.BuildingsData[i].get("rent", []), map.BuildingsData[i]["group"])
    else:
        tile = models.ActionTile(i, map.ActionTiles[i]["name"], map.ActionTiles[i]["action"], map.ActionTiles[i]["amount"])
    print(f"Tile {tile.number} is named {tile.name}.")
    tiles.append(tile)

#Start a game
#Check player's options after moving to a tile
def CheckTile(j):
    players[j].payRent(tiles[players[j].position])
    #players[j].drawCard()
    players[j].buy(tiles[players[j].position])

#Main game loop
round = 0
while (round < roundLimit): 
    for j in range(playerNumbers):
        players[j].move()
        print(f"Player {players[j].number} moved to position {players[j].position} and has {players[j].money} money.")
        CheckTile(j)      
    round += 1

