'''name = []

#to define range of 3 names
for _ in range (3):
   name.append(input("whats your name?"))
   
#to sort the name in alphabetical order   
for n in sorted(name):
    print(f"hello, {n}")'''

#but the inputs gets lost as i have to type them again and again so to solve this we use file I/O
#hence open is a technique to open or read or write from that file

'''name = input("whats your name?")

with open("names.txt", "a") as file: #to write we use w and a for append
    file.write(f"{name}\n")'''
# file.close()

#if we forget to do file.close() we use "with" keyword 

#to read the names from the file 
names =[]
with open("names.txt") as file: # as file is giving a with open...= a variable
    for line in file: 
        names.append(line.rstrip())
        
for name in sorted(names, reverse= True): #sorts in alphabetically order but in reverse since reverse is true but defaultly reverse is at false sayig ascending order
    print(f"hello,{name}")
    
