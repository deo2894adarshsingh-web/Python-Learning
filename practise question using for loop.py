nums = [1,4,9,16,25,36,49,64,72,81,100]
for val in nums:
 print(val)  



 # seraching a number
 nums = [1,4,9,16,25,36,49,64,72,81,100]
 x = 36

 index = 0
for val in nums:
    if (val == x):
        print("element found at index  ",index)
        break
    index = index + 1
else: 
 print('end')