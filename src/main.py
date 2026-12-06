#main.py
#Vojtech Mudra 8.11.2026

#oopMonopolySimulation

#Imports
import models
import map
import gui

#Generate game
players = []
tiles = []
playerNumbers = 4
startingMoney = 1500
roundLimit = 1000
tradeCushion = 3
buyHouseCushion = -500


#Generate players
for i in range(playerNumbers):
    player = models.Agent(i, startingMoney, tradeCushion, buyHouseCushion)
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
    players[j].drawCard(tiles[players[j].position])
    players[j].payRent(tiles[players[j].position], tiles)
    players[j].buy(tiles[players[j].position], tiles)
    players[j].buyHouse(tiles)
    players[j].taxOrJail(tiles[players[j].position])
    players[j].trade(tiles)
    players[j].checkBankruptcy(tiles)


display = gui.MonopolyGUI(tiles, players)

#Main game loop
round = 0
while (round < roundLimit): 
    for j in range(playerNumbers):
        if(players[j].bankrupt == True):
            continue
        players[j].move(0)
        print(f"Player {players[j].number} moved to position {players[j].position} and has {players[j].money} money.")
        CheckTile(j)
        display.update_view()
        if(players[j].sameDice and not players[j].bankrupt and not players[j].jailed):
            players[j].move(0)
            print(f"Player {players[j].number} moved to position {players[j].position} and has {players[j].money} money.")
            CheckTile(j)
            display.update_view()
            if(players[j].sameDice and not players[j].bankrupt and not players[j].jailed):
                players[j].move(1)
                print(f"Player {players[j].number} rolled doubles again and went to jail!")
    round += 1
    if sum(1 for p in players if not p.bankrupt) == 1:
        break

#Game results
print("Game over!")
for j in range(playerNumbers):
    print(f"Player {players[j].number} has {players[j].money} money.")

for k in range(40):
    if hasattr(tiles[k], 'owner') and tiles[k].owner is not None:
        print(f"Tile {tiles[k].number} is owned by player {tiles[k].owner.number} at level {tiles[k].level}.")
    if hasattr(tiles[k], 'owner') and tiles[k].owner is None:
        print(f"Tile {tiles[k].number} is not owned by any player.")

#Lambda calculus
winner = max(players, key=lambda p: p.money)
print(f"Winner is player {winner.number} with {winner.money} money.")

display.show_final()