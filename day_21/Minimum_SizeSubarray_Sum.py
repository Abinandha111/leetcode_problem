"""
Given an array of positive integers nums and a positive integer target, 
return the minimal length of a subarray whose sum is greater than or equal to target. 
If there is no such subarray, return 0 instead.
"""

nums = [2,3,1,2,4,3]
target = 7
        
min_length = len(nums)+1 #7
total=0
left=0 #0,1,2,3,4,6

for right in range(len(nums)): #0,1,2,3,4,5

    total+=nums[right] # 2,5,6,8 === 6 ,10 ==== 6,9

    while total>=target: # 2>=7,5>=7,6>=7,8>=7,10>=7,7>=7,9>=7,7>=7

        min_length=min(min_length,right-left+1)  # (7,4) 4, (4,4) = 4, (4,3) = 3 (3,3) =3 , (3,2) = 2

        total-=nums[left] # 8-2 = 6 , 10-3 = 7 , 7 - 1 =6 , 9-2=7 , 7-4=3
        left+=1 

if min_length==len(nums)+1: # 2==7

    print(0)
else:

    print(min_length)  # 2