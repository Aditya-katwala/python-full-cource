# i = 1
# fact = 1
# n = int(input("Enter value "))
# while i <= n:
#     fact *= i
#     i += 1
# print("factorial of ",n," : ",fact)


fact = 1
n = int(input("Enter value n: "))
for i in range(1,n+1):
    fact *= i
    i += 1
print("Factorial of ",n," : ",fact)