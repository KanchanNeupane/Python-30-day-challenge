import random
#sorting hats 
class Hat:
    houses =["Gryffindor", "Hufflepuff", "Ravenclaw", "Slytherin"]#class variable 
    
    @classmethod    
    def sort(cls, name):
        print(name, "is in", random.choice(cls.houses))
    
    
    
# hat = Hat() #instantiating object
Hat.sort("Harry") 