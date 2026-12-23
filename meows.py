# use of constants where cat meows 3 times declaring at the top in all capitalised saying dont use it its a constant declared
'''MEOWS = 3 #in a large setting we mightnot know ehere 3 is or what 3 constant does so we declare it at the top of it
for _ in range(MEOWS):
    print("meow")'''

# class Cat:
#     MEOWS = 3
    
    
#     def meow(self):
#         for _ in range (Cat.MEOWS):
#             print("Meaow")
            
# cat = Cat()
# cat.meow()

def meow(n: int) -> str: #giving hint that it should be an integer called typehint and the what return value should be. 
    #used for documenting own functions, docstrings   
    """
    Meowing n times
    
    :param n: Number of times to meow
    :type n: int
    :raise TypeError: If n is not an int
    :return: A string of n meows, one per libne
    :rtype: str
    """
    return "meow\n" * n

number: int = int(input("Number: ")) #anotating the typehints giving
meows: str = meow(number)
print(meows, end="")