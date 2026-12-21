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
        if not first:
            raise ValueError("Missing First Name!")
        if house not in ["Gryffindor", "Hufflepuff", "Ravenclaw", "Slytherin"]:
            raise ValueError("Invalid House")
        self.first = first
        self.last = last
        self.middle = middle 
        self.house = house
        # self.patronus = patronus
    
    #str method    
    def __str__(self):
        return f"{self.first} {self.middle} {self. last} is from {self.house}"
    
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
     student = get_student()
    #  '''print("Expecto Patronum!") 
    #  print(student.charisma())'''
     print(student)
     
     
def get_student():
#    student = Student() #creating objects of the class Students
   first = input("First Name: ")
   middle = input("Middle Name: ")
   last = input("Last Name: ")
   house = input("House: ")
#    patronus = input("Patronus: ")
   return Student(first, middle, last, house, ) #passing arguments to the functions to ensure user gives a valid value not just enter mor econtrol to correctness a constructor call

if __name__ == "__main__":
    main()