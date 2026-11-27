"""
You are given an array of integers nums, there is a sliding window of size k which is moving from the very left of the array to the very right. 
You can only see the k numbers in the window. Each time the sliding window moves right by one position.

Return the max sliding window.
"""

from collections import deque # we can add or delete at both side

nums = [4,2,7,1,5]
k=3

window = deque() #empty 4 2
result = [] #empty

for right in range(len(nums)):

    if window and window[0] <= right - k:
        window.popleft()

    while window and nums[window[-1]] <= nums[right]: # 5<=2

        window.pop()

    window.append(right) 

    if right >= k-1: 
        result.append(nums[window[0]]) # 5

print(result)

