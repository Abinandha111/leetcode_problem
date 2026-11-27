"""
Given an unsorted array of integers nums, return the length of the longest consecutive elements sequence.

You must write an algorithm that runs in O(n) time.
"""

nums = [100,4,200,1,3,2]

numSet = set(nums) # {1, 2, 3, 4, 100, 200}

longest =0

for i in numSet: # 1,2,3,4,100,200

    if (i-1) not in numSet: # 0,1,2,3,4,100,200
        length =0 

        while (i+length) in numSet:  # 1,2,3,4,100,200
            length+=1  # 1,2,3,4 => 0,1 => 0,1

        longest = max(longest,length) # (0,4) 4 (4,1) 4 (4,1) 4

print(longest) # 4

        