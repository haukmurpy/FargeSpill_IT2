import pygame as pg
from SpillInstillinger import * 

"""
Setter opp spillerklasse
Med kodinater x og y
"""
class Spiller:
    def __init__(self, x, y):
        self._x = x
        self._y = y
        self._farge = ROD
    
    """
    Lager metode som skal oppdatere 
    """
    def oppdater(self):
        pass
    
    """
    Regner ut pixel possisjonen
    Tegner spilleren som en sirkel
    Skal prøve å endre til png senere
    """
    def tegn(self, vindu):
        x_piksel = self._x * (RUTE_STR + MARGIN) + 25 + (RUTE_STR // 2)
        y_piksel = self._y * (RUTE_STR + MARGIN) + 25 + (RUTE_STR // 2)
        
        pg.draw.circle(vindu, self._farge, (x_piksel, y_piksel), RUTE_STR // 3)