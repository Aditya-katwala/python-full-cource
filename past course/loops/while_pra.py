# i=1
# while i <= 100:
#     print(i)
#     i += 1

# i=100
# while i >= 1:
#     print(i)
#     i -= 1

# n = int(input("Enter value of n: "))
# i=1
# while i <= 10:
#     print(n," * ",i," = ",n*i)
#     i += 1

# num = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
# i=0
# while i < len(num):
#     print(num[i])
#     i += 1

# num = (100, 81, 64, 49, 36, 25, 16, 9, 4, 1)
# i=0
# x=36
# while i < len(num):
#     if(num[i]==x):
#         print(i+1," position")
#     i += 1

# n = int(input("enter value of n: "))
# sum=0
# i=1
# while i <= n:
#     sum=sum+i
#     i += 1
# print("sum : ",sum)

n = int(input("enter value of n:"))
sum=0
fact=1
i=1
while i <= n:
    fact *= i
    i += 1
print("factorial of n : ", fact);