def fibo(n):
    if(n==0):
        return 0
    if(n==1):
        return 1
    return fibo(n-1) + fibo(n-2)
n = int(input("enter a number"))
for i in range(n):
    result = fibo(i)
    print(result)
     
