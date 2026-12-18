a = int(input("Enter value of a: "))
b = int(input("Enter value of b: "))

print("a : ",a)
print("b : ",b)

c = a + b
print(a," + ",b," : ",c)

d = a - b
print(a," - ",b," : ",d)

e = a * b
print(a," * ",b," : ",e)

if b != 0:
    f = a / b
    print(a," / ",b," : ",f)
else:
    print("Error: Divisible by Zero.")

h = a % b
print(a," % ",b," : ",h)

i = a ** b
print(a," ** ",b," : ",i)