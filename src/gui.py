#gui.py
#Vojtech Mudra 8.11.2026

#oopMonopolySimulation

#Imports
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

# Importujeme map.py pro získání jmen a barev (skupin)
import map

PLAYER_COLORS = ['red', 'blue', 'orange', 'purple']

GROUP_COLORS = {
    "Brown": "saddlebrown",
    "Light Blue": "steelblue",
    "Pink": "deeppink",
    "Orange": "darkorange",
    "Red": "red",
    "Yellow": "goldenrod",
    "Green": "forestgreen",
    "Dark Blue": "darkblue",
    "Railroad": "black",
    "Utility": "dimgray"
}

class MonopolyGUI:
    def __init__(self, tiles, players):
        self.tiles = tiles
        self.players = players
        
        plt.ion()
        self.fig = plt.figure(figsize=(16, 9)) 
        self.ax_board = self.fig.add_subplot(121)
        self.ax_chart = self.fig.add_subplot(122)
        self.fig.canvas.manager.set_window_title('Monopoly Simulation')
        
        self.history = {p.number: [p.money] for p in players}
        
        # Datové struktury pro uchování dynamických grafických objektů
        self.tile_rects = {}
        self.level_texts = {}
        self.player_circles = {}
        self.player_labels = {}
        self.chart_lines = {}
        
        # 1. Vykreslíme desku pouze jednou
        self._draw_static_elements()

    #Encapsulation
    def _get_tile_coords(self, index, size=10):
        if index <= 10: return (size - index, 0)
        elif index <= 20: return (0, index - 10)
        elif index <= 30: return (index - 20, size)
        else: return (size, size - (index - 30))

    def _get_outward_rotation(self, index):
        if index == 0: return -45
        if index == 10: return 45
        if index == 20: return -45
        if index == 30: return 45
        if 0 < index < 10: return -90
        if 10 < index < 20: return 0
        if 20 < index < 30: return 90
        if 30 < index < 40: return 0
        return 0

    def _draw_static_elements(self):
        """Vygeneruje statické pozadí, texty a připraví objekty pro animaci."""
        self.ax_board.set_xlim(-5, 15)
        self.ax_board.set_ylim(-5, 15)
        self.ax_board.axis('off')
        self.ax_board.set_title("Herní deska")

        for i in range(40):
            x, y = self._get_tile_coords(i)
            
            tile_name = ""
            group_color = 'black'
            if i in map.BuildingsData:
                tile_name = map.BuildingsData[i]["name"]
                group_color = GROUP_COLORS.get(map.BuildingsData[i]["group"], 'black')
            elif i in map.ActionTiles:
                tile_name = map.ActionTiles[i]["name"]
            
            # Bílý rámeček políčka (uložíme si ho do paměti pro budoucí obarvování)
            rect = patches.Rectangle((x-0.45, y-0.45), 0.9, 0.9, fill=True, color='white', ec='black', lw=2)
            self.ax_board.add_patch(rect)
            self.tile_rects[i] = rect
            
            rotation = self._get_outward_rotation(i)

            # Jména venku (Statická - vykreslí se jen jednou)
            name_x, name_y = x, y
            outward_offset = 3.0  
            if 0 < i < 10: name_y -= outward_offset
            elif 10 < i < 20: name_x -= outward_offset
            elif 20 < i < 30: name_y += outward_offset
            elif 30 < i < 40: name_x += outward_offset
            elif i == 0: name_x += outward_offset*0.7; name_y -= outward_offset*0.7
            elif i == 10: name_x -= outward_offset*0.7; name_y -= outward_offset*0.7
            elif i == 20: name_x -= outward_offset*0.7; name_y += outward_offset*0.7
            elif i == 30: name_x += outward_offset*0.7; name_y += outward_offset*0.7
            
            self.ax_board.text(name_x, name_y, tile_name, ha='center', va='center', 
                               fontsize=6, color=group_color, fontweight='bold', rotation=rotation)
            
            # Čísla políček uvnitř (Statická)
            num_offset_x, num_offset_y = 0, 0
            if 0 < i < 10: num_offset_y = 0.25
            elif 10 < i < 20: num_offset_x = 0.25
            elif 20 < i < 30: num_offset_y = -0.25
            elif 30 < i < 40: num_offset_x = -0.25
            
            self.ax_board.text(x + num_offset_x, y + num_offset_y, str(i), 
                               ha='center', va='center', fontsize=6, color='gray', rotation=rotation)
            
            # Text pro Level budovy (Prázdný objekt, do kterého budeme vpisovat později)
            lvl_text = self.ax_board.text(x, y, "", ha='center', va='center', fontsize=6, rotation=rotation)
            self.level_texts[i] = lvl_text

        # Startovní pozice pro figurky hráčů
        for p in self.players:
            circle = patches.Circle((0, 0), 0.15, color=PLAYER_COLORS[p.number], zorder=5)
            lbl = self.ax_board.text(0, 0, str(p.number), ha='center', va='center', fontsize=6, color='white', zorder=6)
            self.ax_board.add_patch(circle)
            self.player_circles[p.number] = circle
            self.player_labels[p.number] = lbl

        # Inicializace grafu
        self.ax_chart.set_title("Vývoj peněz")
        for p in self.players:
            line, = self.ax_chart.plot([0], [p.money], color=PLAYER_COLORS[p.number], label=f'Hráč {p.number}')
            self.chart_lines[p.number] = line
        self.ax_chart.legend()

    def update_view(self):
        """Bleskově zaktualizuje pouze objekty, které se mohly změnit."""
        # 1. Update políček (Barva ohraničení a text levelu)
        for i in range(40):
            if hasattr(self.tiles[i], 'owner') and self.tiles[i].owner is not None:
                color = PLAYER_COLORS[self.tiles[i].owner.number]
                self.tile_rects[i].set_edgecolor(color)
                
                if hasattr(self.tiles[i], 'level') and self.tiles[i].level > 0:
                    lvl_str = "HOTEL" if self.tiles[i].level == 5 else f"{self.tiles[i].level} H"
                    self.level_texts[i].set_text(lvl_str)
                    self.level_texts[i].set_color(color)
                else:
                    self.level_texts[i].set_text("")
            else:
                self.tile_rects[i].set_edgecolor('black')
                self.level_texts[i].set_text("")

        # 2. Update souřadnic figurek
        for p in self.players:
            if hasattr(p, 'is_active') and not p.is_active:
                self.player_circles[p.number].set_visible(False)
                self.player_labels[p.number].set_visible(False)
                continue 
                
            x, y = self._get_tile_coords(p.position)
            offset_x = (p.number % 2) * 0.2 - 0.1
            offset_y = (p.number // 2) * 0.2 - 0.1
            
            # Posunutí grafického objektu na novou pozici
            self.player_circles[p.number].center = (x + offset_x, y + offset_y)
            self.player_labels[p.number].set_position((x + offset_x, y + offset_y))

        # 3. Update datových křivek v grafu
        for p in self.players:
            self.history[p.number].append(p.money)
            y_data = self.history[p.number]
            x_data = list(range(len(y_data)))
            self.chart_lines[p.number].set_data(x_data, y_data)
        
        # Automatické přizpůsobení os grafu novým datům
        self.ax_chart.relim()
        self.ax_chart.autoscale_view()

        # Rychlé překreslení
        self.fig.canvas.draw_idle()
        self.fig.canvas.flush_events()
        
        # Pauza snížena na naprosté minimum pro maximální rychlost
        plt.pause(0.001) 

    def show_final(self):
        """Zastaví interaktivní režim a udrží okno otevřené na konci hry."""
        plt.ioff()
        plt.show()