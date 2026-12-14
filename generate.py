# from random import choice
import random
#random is a module choice is a function
# coin = random.choice(["heads", "tails"]) #list with two elements originally its seq
# print(coin)

#it prints random number between 1 to 10
number= random.randint( 1, 10)
print (number)

#shuffles
cards=["jack", "queen", "king"]
random.shuffle(cards)
#for the list to print out one by one we use loop
for card in cards:
    print(card)