'''
Dice Roller 

Myles Buchanan 

The purpose of this program is to roll two dice, print the outcome, and use conditional statements
to print the appropriate term for the dice roll. 

No starter code used 

02-13-2026
'''
import random 



print("Welcome to the dice roller\n")

die_1 = random.randint(1,6) 
die_2 =random.randint(1,6)

total = die_1 + die_2

print("Die 1:", die_1, "\nDie 2:", die_2, "\nTotal:", total)

if total == 2:
    term = "Snake Eyes"
elif total == 3:
    term = "Ace Caught a Deuce"
elif total == 4:
    term = "Little Joe from Kokomo"
elif total == 5:
    term = "Little Phoebe"
elif total == 6:
    term = "Jimmy Hicks from the Sticks"
elif total == 7:
    term = "Six Ace"
elif total == 8:
    term = "Eighter from Decatur"
elif total == 9:
    term = "Nina from Pasadena"
elif total == 10:
    term = "Puppy Paws"
elif total == 11:
    term = "Six Five no Jive"
elif total == 12:
    term = "Boxcars"

print("\nTerm:", term)




