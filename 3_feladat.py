"""
Írj egy programot, amely tartalmaz egy 'harommal_oszthatok' nevű függvényt, 
amely a paraméterként átvett listában megvizsgálja, hogy hány darab hárommal osztható szám van, 
és ezzel az értékkel tér vissza! A program tartalmazza a függvény hívását is! 
"""

szamok_listaja = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]

def harommal_oszthatok(list_of_nums):
    counter = 0
    for szam in list_of_nums:
        if szam % 3 == 0:
            counter += 1
    return counter

print(harommal_oszthatok(szamok_listaja))