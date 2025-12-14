def ostahato_szam(random):
import random

db = 0

for _ in range(20):
    szam = random.randint(1, 12)
    if szam % 3 == 0:
        print(szam)
        db += 1

print("Ennyi 3-mal osztható szám volt:", db)