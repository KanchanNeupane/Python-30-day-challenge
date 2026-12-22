# '''def main():
#      student = get_student() #use of tuple by indexing 0, 1 which is immutable but dict are mutable and indexing is no need direct value 
#      if student ["name"] == "Padma":
#          student ["house"] = "Ravenclaw"
#      print(f"{student['name']} is from {student['house']}")
     
     
# def get_student():
#    name =input ("Name: ")
#    house = input("House: ")
#    return {"name": name, "house": house}

# if __name__ == "__main__":
#     main()'''
    
    
#classes
#we can invent custom name and use it

class Student: #capital S 
    #dundus init method
    def __init__(self, first, middle, last, house ):
        self.first = first
        self.last = last
        self.middle = middle 
        self.house = house
        # self.patronus = patronus
    
    #str method    
    def __str__(self):
        return f"{self.first} {self.middle} {self. last} is from {self.house}"
    
    #instansiating object by using cls
    @classmethod
    def get(cls):
        first = input("First Name: ")
        middle = input("Middle Name: ")
        last = input("Last Name: ")
        house = input("House: ")
        return cls(first, middle, last,  house)
    
    #Getter : gets some attribute
    #why do this because we cant just control value of house if someone (updates somewhere) does it gets valueerror
    
    # @property
    # def first(self):
    #     return self._first
    
    # @first.setter
    # def first(self, first):
    #     if not first:
    #         raise ValueError("Invalid First Name!")
    #     self._first = first
        
        
    # @property
    # def house(self): #defining a method
    #     return self._house #if there is underscore please dont touch it making it private but things might go wrong bhanera bhanne method kinaki its not really private.
    
    # #Setter : sets some values
    # @house.setter
    # def house(self, house):
    #     if house not in ["Gryffindor", "ufflepuff", "Ravenclaw", "Slytherin"]:
    #         raise ValueError("Invalid house")
    #     self._house = house
    
    # '''def charisma(self):
    #     match self.patronus:
    #         case "Stag":
    #             return "🐎"
    #         case "Otter":
    #             return "🦦"
    #         case "Jack Russell terrier":
    #             return "🐕"
    #         case _:
    #             return"🪄"'''
    
def main():
     student = Student.get()
    #  '''print("Expecto Patronum!") 
    #  print(student.charisma())'''
     print(student)
     

if __name__ == "__main__":
    main()