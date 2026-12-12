'''students = ["Hermione", "Harry", "Ron", "Draco"]

#to index indent in the list we use [0]

print(students[0])
print(students[1])
print(students[2])'''

#using for loop to print student names
'''for student in students:
    print(student)'''

# for i in range(len(students)): #here len is nested in range because range only takes integer so len helps to take students as in strings but counts how many value
#     print(i+1, students[i]) #here 


#dict
'''students = {"Hermoine":"Gryffindor", 
            "Harry":"Gryffindor",
            "Ron":"Gryffindor",
            "Draco":"Slytherin"
            }

for student in students:
    print(student, students[student], sep=",") #here student is hemoine and all now use of bracket will get the house too

'''
#here we ussed list[] and dict{} to keep many values and keys   
students = [
    {"name":"hermoine","house":"Gryffindor","patronus":"Otter"},
    {"name":"Harry","house":"Gryffindor","patronus":"stag"},
    {"name":"Ron","house":"Gryffindor","patronus":"Jack russell"},
    {"name":"Draco","house":"Slytherin","patronus":"None"}
]

for student in students:
    print(student["name"], student["house"], student["patronus"], sep="|")