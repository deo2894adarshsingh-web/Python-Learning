def sum(n):
    if(n==0):
        return 0
    return sum(n-1) + n
    return  sum
num = int(input("enter a number"))
result = sum(num)
print("sum =",result)

#recursion in preparing fruits in list
def print_list(list,idx=0):
    if(idx==len(list)):
        return 
    print(list[idx])
    print_list(list, idx+1)
heroes=["a","h","h"]
print_list(heroes)

