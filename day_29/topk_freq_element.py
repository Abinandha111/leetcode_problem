"""Given an integer array nums and an integer k, return the k most frequent elements. 
You may return the answer in any order."""

nums = [1,1,1,2,2,3,3]
k = 2

count = {}

for i in nums:

    count[i] = count.get(i,0) + 1 # 1:3,2:2,3:1

sorted_num = sorted(count , key=count.get , reverse=True) #


result = sorted_num[:k]

print(result)

