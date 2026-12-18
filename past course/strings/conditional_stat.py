name = input("enter your name : ")
age = int(input("enter Your age : "))
marks = int(input("enter marks of 5 subjects out of 500 : "))
per = marks/5

print("name : ",name)
print("age : ",age)
print("marks : ",marks)
print("percentage : ",per)

if(per > 80):
    print("Distinction")
elif(per > 70):
    print("First Class")
elif(per > 60):
    print("Second Class")
elif(per > 40):
    print("Third Class")
else:
    print("Fail!!")