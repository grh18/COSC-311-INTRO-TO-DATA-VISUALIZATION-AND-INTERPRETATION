a = range(1,21)
b = []
c = 0

for i in a:
    c += i
    b.append(c)
    
print(b)

sumEvens = 0
sumOdds = 0

for i in b:
    if i % 2 == 0:
        sumEvens += i
    else:
        sumOdds += i

print('Sum of Evens: ',sumEvens)        
print('Sum of Odds: ',sumOdds)

def tennis_decision(outlook,humid,wind):
    if outlook == 'Overcast':
        print('Yes')
    else:
        if outlook == 'Sunny' and humid == 'Normal':
            print('Yes')
        elif outlook == 'Rain' and wind == 'Weak':
            print('Yes')
        else:
            print('No')

tennis_decision('Sunny', 'High', 'Weak')
tennis_decision('Overcast', 'Normal', 'Strong')
tennis_decision('Rain', 'High', 'Strong')

def octogon(L):
     for i in range(L):
        spaces = L - i - 1
        stars = L + 2 * i
        print(" " * spaces + "*" * stars)

     for j in range(L-2):
        print("*" * (L + 2 * (L - 1)))

     for k in range(L - 1, -1, -1):
        spaces = L - k - 1
        stars = L + 2 * k
        print(" " * spaces + "*" * stars)
         
L = 0
while L < 2: 
    L = int(input("Enter side length (>= 2): "))

    if L < 2:
        print("Side length must be 2 or greater.")

octogon(L)

import random

def roll_dice(n):
    counts = {}
    #print(counts) #for testing that it creates an empty dictionary

    for index in range(2,13):
        counts[index] = 0
        #print(counts) # To check that the dictionary has all the counts (2-12 with a value of 0 to each one.)
    
    for i in range(n): 
        d1 = random.randint(1,6)
        d2 = random.randint(1,6)
        total = d1 + d2
        counts[total] += 1
        #print(counts) 
        #print(total) # Test if logic works out. 

    print(f"Probabilities for rolling {n} times")

    for index in range(2,13):
        probability = (counts[index] / n) * 100
        print(f"{index}:{probability: .2f}%")

roll_dice(100)
roll_dice(100000)