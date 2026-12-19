#to reformat user input to data we want
import re

#:= walrus operator if and only if 
name = input("Whats your name? ").strip()
if matches := re.search(r"^(.+), (.+)$", name):
    name = matches.group(2)+" " + matches.group(1)
print(f"hello, {name}")
