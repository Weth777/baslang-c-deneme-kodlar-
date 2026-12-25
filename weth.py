import random
import time

renkler = [31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45]
i = 1

while True:
    renk = random.choice(renkler)
    print(f"\033[{renk}m{i} - Seni seviyorum\033[0m")
    i += 1
    time.sleep(0.02)  # Çok hızlı akıp ekranı kilitlememesi için ufak bir gecikme