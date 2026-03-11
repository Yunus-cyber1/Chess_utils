# -*- coding: utf-8 -*-
"""
Created on Wed Mar 11 10:23:38 2026

@author: user
"""

from colorama import init, Fore
from models import Knight, Rook, Bishop, Queen, King, Pawn
from utils import cell_to_coords, draw_board

init(autoreset=True)

# Map English names to Classes
PIECES = {
    'knight': Knight, 'rook': Rook, 'bishop': Bishop,
    'queen': Queen, 'king': King, 'pawn': Pawn
}

def main():
    print(Fore.CYAN + "=== Chess Path Visualizer ===")
    try:
        name = input("Enter piece (knight, rook, bishop, queen, king, pawn): ").lower().strip()
        cell = input("Enter position (e.g., d4): ").lower().strip()
        
        x, y = cell_to_coords(cell)
        
        if name in PIECES:
            piece = PIECES[name](x, y)
            draw_board(piece, name)
        else:
            print(Fore.RED + f"Error: '{name}' is not a valid piece name.")
            
    except Exception as e:
        # f-строка объединяет наш текст и техническое описание ошибки
        print(Fore.RED + f"Something went wrong: {e}")

if __name__ == "__main__":
    main()
