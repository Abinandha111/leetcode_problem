"""
Given an integer array nums sorted in non-decreasing order, remove the duplicates in-place such that each unique element appears only once. 
The relative order of the elements should be kept the same.

Consider the number of unique elements in nums to be k​​​​​​​​​​​​​​. After removing duplicates, return the number of unique elements k.

The first k elements of nums should contain the unique numbers in sorted order. The remaining elements beyond index k - 1 can be ignored.
"""
nums = [0,1, 1, 2, 2, 3]

k = 1

for i in range(1,len(nums)): 

    if nums[i]!=nums[i-1]:
        nums[k]=nums[i]

        k=k+1


print(k,nums[:k]) # or print(k)