#Vojtech Mudra 8.11.2026

#oopMonopolySimulation

#Imports
import models
import map

#Generate game
playerNumbers = [0, 1, 2, 3]
startingMoney = 1000

#Generate players
for i in range(len(playerNumbers)):
    player = models.Agent(i, startingMoney)
    #print(f"Player {player.number} has {player.money} money and is at position {player.position}.")

#Generate map
for i in range(40):
    tile = models.Tile(i, map.TileName[i])
    #print(f"Tile {tile.number} is named {tile.name}.")
