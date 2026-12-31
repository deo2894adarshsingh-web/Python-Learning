def factorial(n):
    fact = 1
    for i in range(1,n+1):
     fact = fact * i
    return fact
num = int(input("enter a number"))
result = factorial(num)
print("factorial",result)


#factorial new version
def factorial(n):
    fact = 1
    for i in range(1,n+1):
     fact = fact * i
    return fact
num = int(input("enter number"))
factorial(num)
print(factorial(num))


#sum of n number using function
def sum(n):
   total  = 0
   for i in range(1,n+1):
    total = total + i
   return total
num = int(input("enter a  number"))
result = sum(num)
print("sum=", result)



