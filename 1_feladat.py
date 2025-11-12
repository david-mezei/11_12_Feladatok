"""
Írj egy programot, amely tartalmaz egy 'osszegzo' nevű függvényt,
ami a paraméterként átvett listaelemeket (egész számokat) összeadja és az összegükkel tér vissza! 
A program tartalmazza a függvény hívását is! 
"""

szamok_listaja = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]

def osszegzo(list_of_nums):
    counter = 0
    for szam in szamok_listaja:
        counter += szam
    return counter

print(f"A megadott számok összege: {osszegzo(szamok_listaja)}")