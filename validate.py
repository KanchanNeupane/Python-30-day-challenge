import re

email = input("whats your email?").strip()
#. any character except newline
#* 0 or more
#+ 1 or more
#? 0 or 1 repetation
# {m} m repetation
#{m,n} m,n repetation
#^ caret symbol matches start of the string
#$ dollar symbol matches end of the string
#[] set of characters
#[^] complementing the set
#\w word as well as number as well as underscore
#\W not a word character
#\d decimal
#\D not a decimal character

if re.search(r"^(\w|\.)+@(\w+\.)?(\w|gmail)+\.(com|edu)$", email, re.IGNORECASE): #here r is the raw string to specify the backslash has a escape character ie . doesnt mean any character but a literal periodt
    print("valid")
else:
    print("invalid")