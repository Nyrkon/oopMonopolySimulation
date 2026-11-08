#main.py
#Vojtech Mudra 8.11.2026

#oopMonopolySimulation

#Imports
import models
import map

#Generate game
playerNumbers = 4
startingMoney = 1500

#Generate players
for i in range(playerNumbers):
    player = models.Agent(i, startingMoney)
    print(f"Player {player.number} has {player.money} money and is at position {player.position}.")

#Generate map
for i in range(40):
    if(i in map.BuildingsData):
        tile = models.Building(i, map.BuildingsData[i]["name"], map.BuildingsData[i]["price"], map.BuildingsData[i].get("rent", []), map.BuildingsData[i]["group"], 0)
    else:
        tile = models.ActionTile(i, map.ActionTiles[i]["name"], map.ActionTiles[i]["action"], map.ActionTiles[i]["amount"])
    print(f"Tile {tile.number} is named {tile.name}.")
