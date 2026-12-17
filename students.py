# '''with open("students.csv") as file:
#     for line in file:
#         name, house = line.rstrip().split(",") #split comes with str here rstrip will remove whitespaces while strip will separate with comma and splits
#         print(f"{name} is in {house}") '''
        #print(f"{row[0]} is in{row[1]}")index 0 is first element and 1 is second bhanera declaare gareko
# 


import csv

name = input("whats your name? ")
home = input("wheres your home? ")

with open("students.csv", "a") as file:
    writer = csv.DictWriter(file, fieldnames=["name", "home"])
    writer.writerow({"name": name, "home": home})