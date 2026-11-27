"""
Given an integer array nums, return true if any value appears at least twice in the array, and return false if every element is distinct
"""
nums = [1,2,3,1]

lst=[]
for i in nums:
    if i in lst:
        
        print(True) 
        break
    else:

        lst.append(i)
else:
    print(False)




