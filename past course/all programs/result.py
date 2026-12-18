guj = int(input("Enter marks of the Gujarati: "))
eng = int(input("Enter marks of the English: "))
acc = int(input("Enter Marks of the Account: ")) 
eco = int(input("Enter marks of the Economics: "))
ba = int(input("Enter marks of the Bussiness: "))

print("Gujarati: ",guj)
print("English: ",eng)
print("Account: ",acc)
print("Economics: ",eco)
print("Bussiness: ",ba)

total = guj + eng + acc + eco + ba
print("Total Marks : ",total)

per = total / 5
print("percentage : ",per)

if per > 80:
    print("Distinction")
elif per > 70:
    print("First Class")
elif per > 60:
    print("Second Class")
elif per > 40:
    print("Third Class")
else:
    print("Fail !!")