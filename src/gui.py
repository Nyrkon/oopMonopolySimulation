#gui.py
#Vojtech Mudra 8.11.2026

#oopMonopolySimulation

#Imports
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

PLAYER_COLORS = ['red', 'blue', 'orange', 'purple']

class MonopolyGUI:
    def __init__(self, tiles, players):
        self.tiles = tiles
        self.players = players
        
        # Zapnutí interaktivního režimu (neblokuje běh programu)
        plt.ion()
        self.fig = plt.figure(figsize=(12, 6))
        self.ax_board = self.fig.add_subplot(121)
        self.ax_chart = self.fig.add_subplot(122)
        self.fig.canvas.manager.set_window_title('Monopoly Simulation')
        
        self.history = {p.number: [p.money] for p in players}

    def _get_tile_coords(self, index, size=10):
        """Vrátí středovou (x,y) souřadnici políčka na mřížce."""
        if index <= 10:
            return (size - index, 0)
        elif index <= 20:
            return (0, index - 10)
        elif index <= 30:
            return (index - 20, size)
        else:
            return (size, size - (index - 30))

    def update_view(self):
        """Překreslí desku a graf. Volá se z main.py v každém kole."""
        # 1. Překreslení desky
        self.ax_board.clear()
        self.ax_board.set_xlim(-1, 11)
        self.ax_board.set_ylim(-1, 11)
        self.ax_board.axis('off')
        self.ax_board.set_title("Herní deska")

        # Kreslení políček
        for i in range(40):
            x, y = self._get_tile_coords(i)
            # Rámeček políčka (pokud má majitele, použije jeho barvu)
            edge_color = 'black'
            if hasattr(self.tiles[i], 'owner') and self.tiles[i].owner is not None:
                edge_color = PLAYER_COLORS[self.tiles[i].owner.number]
            
            rect = patches.Rectangle((x-0.4, y-0.4), 0.8, 0.8, fill=True, color='white', ec=edge_color, lw=2)
            self.ax_board.add_patch(rect)
            self.ax_board.text(x, y, str(i), ha='center', va='center', fontsize=8, color='gray')

        # Kreslení figurek hráčů
        for p in self.players:
            x, y = self._get_tile_coords(p.position)
            # Drobné posunutí, aby se hráči nepřekrývali přesně
            offset_x = (p.number % 2) * 0.2 - 0.1
            offset_y = (p.number // 2) * 0.2 - 0.1
            circle = patches.Circle((x + offset_x, y + offset_y), 0.15, color=PLAYER_COLORS[p.number], zorder=5)
            self.ax_board.add_patch(circle)

        # 2. Aktualizace historie a překreslení grafu peněz
        self.ax_chart.clear()
        self.ax_chart.set_title("Vývoj peněz")
        
        for p in self.players:
            self.history[p.number].append(p.money)
            self.ax_chart.plot(self.history[p.number], color=PLAYER_COLORS[p.number], label=f'Hráč {p.number}')
        
        self.ax_chart.legend()

        # Překreslení na obrazovku a krátká pauza pro animaci
        self.fig.canvas.draw()
        self.fig.canvas.flush_events()
        plt.pause(0.1)  # Tímto se řídí rychlost simulace (0.1 = 100ms na krok)

    def show_final(self):
        """Zastaví interaktivní režim a udrží okno otevřené na konci hry."""
        plt.ioff()
        plt.show()