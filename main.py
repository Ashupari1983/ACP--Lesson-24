import random

Letters_low = ('a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z')
Letters_upp = ('A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z')

C1 = str(random.randint(1, 9))
C2 = str(random.randint(1, 9))
C3 = random.choice(Letters_low)
C4 = random.choice(Letters_upp)
C5 = str(random.randint(1, 9))
C6 = random.choice(Letters_low)
C7 = str(random.randint(1, 9))
C8 = random.choice(Letters_upp)

Password = C1 + C2 + C3 + C4 + C5 + C6 + C7 + C8

print('Your computer generated password is:')
print('\n' + Password)