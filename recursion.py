#recurrsive function
def show(n):
    if(n==0):#base case
        return
    print(n)
    show (n-1)
num = int(input("enter a number"))
show(num)


#recursion factorial 
def fact(n):
    if(n==0):
     return 1
    return n*fact(n-1)
num = int(input("enter a number"))
result = fact(num)
print("factorial =",result)
 