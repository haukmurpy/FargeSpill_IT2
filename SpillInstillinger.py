"""
Setter opp farger som skal bli tatt i bruk
"""
HVIT = (255, 255, 255)
SVART = (0, 0, 0)
MORK_GRAA = (40, 40, 40)
LYS_GRAA = (200, 200, 200)
GRONN = (0, 255, 100)
ROD = (255, 50, 50) 


"""
setter framrate til 60
legger navn på spillet
"""
FPS = 60
TITTEL = "FargeSpill IT2"

"""
Her skal jeg sette opp spillerbrettet
størrelsen STR = x^2

Rutestørrelsen er gitt i pixler
Margin definerer avstand mellom rutene
"""
STR = 9             
RUTE_STR = 45       
MARGIN = 5          

"""
Regner ut størrelse på videuet spillet vises i
For å lettere gjøre endringer senere
"""
VINDU_STR = (RUTE_STR + MARGIN) * STR + 50