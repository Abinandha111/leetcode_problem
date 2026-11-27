"""
Given an integer array nums, return all the triplets [nums[i], nums[j], nums[k]] such that i != j, i != k, and j != k, and nums[i] + nums[j] + nums[k] == 0.

Notice that the solution set must not contain duplicate triplets
"""

nums = [-1,0,1,2,-1,-4,1,0]
n=len(nums)

# for i in range(n):
#     for j in range(n - i - 1):
#         if nums[j] > nums[j + 1]:
#             temp = nums[j]
#             nums[j] = nums[j + 1]
#             nums[j + 1] = temp

nums.sort() #[-4,-1,-1,0,1,2]
result = []


for i in range(n- 2): # 6-2 = 4 => 3

    if i > 0 and nums[i] == nums[i - 1]: # 0
        continue

    left = i + 1 # 1
    right = n - 1 #5

    while left < right: # 1< 5
        total = nums[i] + nums[left] + nums[right]

        if total == 0:
            result.append([nums[i], nums[left], nums[right]])

            left += 1 # 2
            right -= 1 # 4

            while left < right and nums[left] == nums[left - 1]: # 2<4 
                left += 1

            while left < right and nums[right] == nums[right + 1]:
                right -= 1

        elif total < 0:
            left += 1

        else:
            right -= 1

print(result)