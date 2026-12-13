#value error
#invalid for strings since we used int
'''while True: #now loop helps to prompt again and again for ex whats x is asked until i try and add integer
    try:
         x = int(input("whats x? ")) #here x is being assigned right to left so down in x there is not defined
     # its is casesensitive so we need to write in title form
     #error handling
    except ValueError:
        print("x is not an integer")
    else:#here else is used to handle the name error since we moved print from above inside try to down, mutually exclusion
    #name error, name of variable is not defined or sth related to variables name    
    #    print(f"x is {x}") #cant use this here while using loop since giving int value also it goes on asking again and again
         break

print(f"x is {x}")'''



#another way
#by making function
'''def main():
    x= get_int()
    print(f"x is {x}")
    
def get_int():
    while True:
        try:
             return int(input("Whats x? "))
        except ValueError:
            pass # print("x is not an integer") we can prrint but if you dint wanna say anything ir do anything about error you can ust use pass
        # else:
        #     return x

main()
'''
#by passing function arguments
def main():
    x= get_int("Whats x? ")
    print(f"x is {x}")
    
def get_int(prompt): #what prompt to show they need not need to what is being asked
    while True:
        try:
             return int(input(prompt))
        except ValueError:
            pass # print("x is not an integer") we can prrint but if you dint wanna say anything ir do anything about error you can ust use pass
        # else:
        #     return x

main()
