import pygame as pg
import sys
from SpillInstillinger import * 
from Sprites import * 
"""
Importerer Spillerklasse og spill innstillinger
"""

pg.init()
skjerm = pg.display.set_mode((VINDU_STR, VINDU_STR))
pg.display.set_caption(TITTEL)
klokke = pg.time.Clock()
"""
Setter opp skjerm og tid
"""


spiller = Spiller(STR - 1, STR - 1)

"""
Lager objektet aka spiller
"""



"""
Neste steg er selve spill løkken
Setter opp for å kunne krysse ut spill fanen
Kaller på funksjonen oppdater
Setter bakgrunn
Kaller på at spiller skal bli tegnet
Setter framerate/FPS
"""
while True:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            pg.quit()
            sys.exit()

    spiller.oppdater()

    skjerm.fill(MORK_GRAA) 
    
    spiller.tegn(skjerm)   

    pg.display.flip()      
    klokke.tick(FPS)       