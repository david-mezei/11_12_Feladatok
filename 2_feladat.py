"""
Írj egy programot, amely tartalmaz egy 'paros_e' nevű függvényt, amely True értékkel tér vissza, 
ha a paraméterként átvett listaelemek (egész számok) között van páros, ellenkező esetben a visszatérési érték False! 
A program tartalmazza a függvény hívását is! 
"""

szamok_listaja = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]
paratlan_szamok_listaja = [1,3,5,7,9,11,13,15,17,19]

def paros_e(list_of_nums):
    for szam in list_of_nums:
        if szam % 2 == 0:
            return True
    return False

print(paros_e(szamok_listaja))

print(paros_e(paratlan_szamok_listaja))