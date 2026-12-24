#dictionary comprehension
students = ["Hermoine", "Harry", "Ron"]

# gryffindors = {student: "Gryffindor" for student in students}
# print(gryffindors)

#enumerate
for i, student in enumerate(students):
    print(i+1, student)

