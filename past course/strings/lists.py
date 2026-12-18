# lists
marks = [95,85,75,65,55]
print(marks);
print(type(marks))
print(marks[0])
print(marks[2])
print(len(marks))

student = ["Aditya",19,"surat"]
student[0]="Suresh"
print(student)

# slicing
print(marks[0:3])
print(marks[:4])
print(marks[2:])
print(marks[-2:-1])

# list methods
list = ["Banana","Chicoo","Apple","Dadam"]
list.append("papaya")
print(list)

list.sort()
print(list)
list.sort(reverse=True)
print(list)
list.reverse()
print(list)
#insert
list.insert(2,"Mango")
print(list)
#remove
list.remove("Dadam")
print(list)
#pop
list.pop(3)
print(list)
