student = {
     'name' : 'ali', 'age' : 20, 'grade' : 18.5
     }

student['name'] = 'hasan'
student['age'] = 18

student.update({'avg':20})

del student['age']

student['study']="computer"

print(student)

print(student.keys())

print(student.values())

print("///////////////////////")

for keys in student.keys():
    print(keys)

print("///////////////////////")

for value in student.values():
    print(value)

print("///////////////////////")
 