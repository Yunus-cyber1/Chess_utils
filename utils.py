# -*- coding: utf-8 -*-
"""
Created on Wed Mar 11 10:21:57 2026

@author: user
"""
from colorama import Fore, Back, Style

def cell_to_coords(cell_str):
    """Превращает 'e2' в (5, 2) с проверкой ввода."""
    if len(cell_str) != 2:
        raise ValueError("Position must be 2 characters (e.g., 'e2')")
    
    col_char = cell_str[0].lower()
    row_char = cell_str[1]
    
    if not ('a' <= col_char <= 'h'):
        raise ValueError(f"Invalid column '{col_char}'. Use a-h.")
    if not (row_char.isdigit() and '1' <= row_char <= '8'):
        raise ValueError(f"Invalid row '{row_char}'. Use 1-8.")
        
    return ord(col_char) - ord('a') + 1, int(row_char)

def draw_board(piece, piece_name):
    icons = {
        'knight': '♞', 'rook': '♜', 'bishop': '♝', 
        'queen': '♛', 'king': '♚', 'pawn': '♟'
    }
    icon = icons.get(piece_name.lower(), '?')
    
    # Собираем доску в буфер для скорости
    output = []
    
    # 1. Увеличиваем отступы в заголовке (буквы)
    output.append("\n     a   b   c   d   e   f   g   h\n")
    output.append("   +--------------------------------+\n")
    
    for row in range(8, 0, -1):
        line = [f" {row} |"]
        for col in range(1, 9):
            if col == piece.x and row == piece.y:
                # Клетка с фигурой: 4 символа ширины
                # Один пробел до, один после и один "невидимый" запас
                cell = Back.CYAN + Fore.WHITE + Style.BRIGHT + f" {icon} " + Style.RESET_ALL
            elif piece.can_move_to(col, row):
                # Клетка с ходом: 4 символа (" * ")
                cell = Back.GREEN + Fore.BLACK + "  * " + Style.RESET_ALL
            else:
                # Пустая клетка: ровно 4 пробела
                color = Back.BLACK if (row + col) % 2 == 0 else Back.WHITE
                cell = color + "    " + Style.RESET_ALL
            line.append(cell)
        
        line.append(f"| {row}\n")
        output.append("".join(line))
    
    output.append("   +--------------------------------+\n")
    output.append("     a   b   c   d   e   f   g   h\n")
    
    print("".join(output))