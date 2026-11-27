"""
Given an integer array nums sorted in non-decreasing order, 
return an array of the squares of each number sorted in non-decreasing order.
"""

nums = [-4,-1,0,3,10]


left = 0 # 0,1
right = len(nums) - 1 # 4,3,2
result = [0] * len(nums) # [0,1,9,16,100]

pos = len(nums) -1 #4,3,2

while left<=right: #0<=4 , 0<=3 ,1<=3 , 1<=2

    left_square = nums[left] * nums[left] #16,16,1,1
    right_square = nums[right] * nums[right] #100,9,9,0

    if left_square > right_square: # 16>100,16>9,1<9,1<0

        result[pos] = left_square 
        left+=1

    else:

        result[pos] = right_square 
        right-=1

    pos-=1

print(result)





    