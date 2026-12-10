#asking the user for their name, strip removes whitespaces title capitalises each words first letter
name = input("What's your name? ").strip().title()
#splitting the name into first and last
first,last=name.split()
#print their name i used f string,
print(f"hello {first}")