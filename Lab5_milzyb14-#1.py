'''
Dice Roller 

Myles Buchanan 

The purpose of this program is to roll two dice, print the outcome, and use conditional statements
to print the appropriate term for the dice roll. 

No starter code used 

02-13-2026
'''
import random 

print()
print("Welcome to The Dice Roller!\n")

message = " "
while message != "quit":
        message = input("Type 'quit' to exit: ")
        print(message)

        die_1 = random.randint(1,6) 
        die_2 = random.randint(1,6)

        total = die_1 + die_2

        print("Die 1:", die_1, "\nDie 2:", die_2, "\nTotal:", total)


        if total == 2:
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
        elif die_1 ==5 and die_2 ==5:
            term = "Puppy Paws"
        elif total == 11:
            term = "Six Five no Jive"
        elif total == 12:
            term = "Boxcars"
        else:
            term = "No special term for this roll"

        print("\nTerm:", term)
        print()




