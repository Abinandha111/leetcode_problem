"""
Given an array nums of size n, return the majority element.

The majority element is the element that appears more than ⌊n / 2⌋ times. 
You may assume that the majority element always exists in the array.
"""

nums = [3,2,2,4,4,4,4]

for i in nums:
    count = nums.count(i)
    if count > len(nums)//2: # 7//2 = 3.5 => 3
        print(i)
        break

else:

    print(False)

    