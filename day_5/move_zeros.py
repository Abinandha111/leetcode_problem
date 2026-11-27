"""
Given an integer array nums, move all 0's to the end of it while maintaining the relative order of the non-zero elements.

Note that you must do this in-place without making a copy of the array.
"""

nums = [0, 1, 0, 0, 12]
pos=0 

for i in range(len(nums)):
    if nums[i]!=0: 
        nums[pos]=nums[i]
        pos+=1
for i in range(pos,len(nums)):
    nums[i]=0

print(nums)  # Output: [1, 3, 12, 0, 0]