'''
Dice Roller 

Myles Buchanan 

The purpose of this program is to roll two dice, print the outcome, and use conditional statements
to print the appropriate term for the dice roll. 

No starter code used 

02-13-2026


'''

import random 

print("Welcome to the dice roller!")
#print("Press enter to roll the dice!")
#print("The dice will keep rolling until you hit ESC")

die_1 = random.randint(1,6) 
die_2 =random.randint(1,6)

total = die_1 + die_2

print(die_1, die_2, "Total:", total)

if die_1 == 1 and die_2 == 1:
    term = "Snake Eyes"
elif die_1 == 1 and die_2 == 2 or die_1 == 2 and die_2 == 1:
    term = "Ace Caught a Deuce"
elif die_1 == 2 and die_2 == 2:
    term = "Little Joe from Kokomo"
elif die_1 == 1 and die_2 == 4 or die_1 == 4 and die_2 == 1:
    term = "Little Phoebe"
elif die_1 == 2 and die_2 == 3 or die_1 == 3 and die_2 == 2:
    term = "Little Phoebe"
elif die_1 == 3 and die_2 == 3:
    term = "Jimmy Hicks from the Sticks"
elif die_1 == 6 and die_2 == 1 or die_1 == 1 and die_2 == 6:
    term = "Six Ace"
elif die_1 == 4 and die_2 == 4:
    term = "Eighter from Decatur"
elif die_1 == 3 and die_2 == 6 or die_1 == 6 and die_2 ==3:
    term = "Nina from Pasadena"
elif die_1 == 4 and die_2 == 5 or die_1 == 5 and die_2 == 4:
    term = "Nina from Pasadena"
elif die_1 == 5 and die_2 ==5:
    term = "Puppy Paws"
elif die_1 == 5 and die_2 == 5 or die_1 == 6 and die_2 == 6:
    term = "Six Five no Jive"
elif die_1 == 6 and die_2 == 6:
    term = "Boxcars"

#print("Die 1: ", die_1, " Die 2: ", die_2, " Term: ", term)
print("Term:", term)




