#Generate game
import models

playerNumbers = [0, 1, 2, 3]
startingMoney = 1000

#Generate players
for i in range(len(playerNumbers)):
    player = models.Agent(i, startingMoney)
    print(f"Player {player.number} has {player.money} money and is at position {player.position}.")

#Generate buildings
