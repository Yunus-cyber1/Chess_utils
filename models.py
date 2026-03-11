# -*- coding: utf-8 -*-
"""
Created on Wed Mar 11 10:19:54 2026

@author: user
"""

class ChessPiece:
    def __init__(self, x, y, color='white'):
        self.x = x
        self.y = y
        self.color = color

    def is_on_board(self, x, y):
        return 1 <= x <= 8 and 1 <= y <= 8

class Knight(ChessPiece):
    def can_move_to(self, nx, ny):
        return self.is_on_board(nx, ny) and abs(self.x - nx) * abs(self.y - ny) == 2

class Rook(ChessPiece):
    def can_move_to(self, nx, ny):
        return self.is_on_board(nx, ny) and (self.x == nx or self.y == ny)

class Bishop(ChessPiece):
    def can_move_to(self, nx, ny):
        return self.is_on_board(nx, ny) and abs(self.x - nx) == abs(self.y - ny)

class Queen(ChessPiece):
    def can_move_to(self, nx, ny):
        return self.is_on_board(nx, ny) and (self.x == nx or self.y == ny or abs(self.x - nx) == abs(self.y - ny))

class King(ChessPiece):
    def can_move_to(self, nx, ny):
        return self.is_on_board(nx, ny) and abs(self.x - nx) <= 1 and abs(self.y - ny) <= 1

class Pawn(ChessPiece):
    def can_move_to(self, nx, ny):
        if not self.is_on_board(nx, ny): return False
        direction = 1 if self.color == 'white' else -1
        return nx == self.x and ny == self.y + direction