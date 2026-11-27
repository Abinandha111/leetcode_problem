"""
You are given an integer array nums consisting of n elements, and an integer k.

Find a contiguous subarray whose length is equal to k that has the maximum average value and return this value. 
Any answer with a calculation error less than 10-5 will be accepted.


"""

nums = [3,2,0,7]

k = 1

current_sum = 0

current_sum=sum(nums[:k]) # 3+2+0 = 5 

max_sum = current_sum # 5 

for i in range(k,len(nums)): # 3

    current_sum = current_sum - nums[i-k] + nums[i] #  5 - 3 + 7 = 9

    max_sum = max(max_sum,current_sum) #   (5,9) = 9

print(max_sum/k) # 9/3 = 3

