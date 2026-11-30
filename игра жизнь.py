import numpy as np
import time
import os
n = 10
m = 20
pole = np.random.randint(0, 2, (n, m))
def sosedi(pole):
    a = np.zeros((n, m), dtype=int)

    for i in range(-1, 2):
        for j in range(-1, 2):
            if i == 0 and j == 0:
                continue
            a += np.roll(pole, (i, j), axis=(0, 1))
    return a
def next_step(pole):
    a = sosedi(pole)
    new_pole = np.zeros((n, m), dtype=int)
    new_pole[(pole == 0) & (a == 3)] = 1
    new_pole[(pole == 1) & ((a == 2) | (a == 3))] = 1
    return new_pole
generation = 0
while True:
    os.system("cls")
    print("Игра Жизнь")
    print("Поколение:", generation)
    print()
    for row in pole:
        print(" ".join("■" if x == 1 else "·" for x in row))
    pole = next_step(pole)
    generation += 1
    time.sleep(0.5)



