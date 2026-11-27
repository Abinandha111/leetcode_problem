"""
You are given an array nums with n objects colored red, white, or blue, sort them in-place so that objects of the same color are adjacent, with the colors in the order red, white, and blue.

We will use the integers 0, 1, and 2 to represent the color red, white, and blue, respectively.

You must solve this problem without using the library's sort function
"""
nums = [2, 0, 2, 1, 1, 0]

low = 0
mid = 0
high = len(nums) - 1  # 4,3

while mid <= high: # 0<=4 ,0<=3

    if nums[mid] == 0: 

        nums[low], nums[mid] = nums[mid], nums[low] 

        low += 1
        mid += 1

    elif nums[mid] == 1:

        mid += 1

    elif nums[mid] == 2: # nums[mid] = nums[0] = 2

        nums[mid], nums[high] = nums[high], nums[mid] # 2,0=0,2

        high -= 1 
        mid += 1

print(nums)