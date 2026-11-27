"""
You are visiting a farm that has a single row of fruit trees arranged from left to right. 
The trees are represented by an integer array fruits where fruits[i] is the type of fruit the ith tree produces.

You want to collect as much fruit as possible. However, the owner has some strict rules that you must follow:

You only have two baskets, and each basket can only hold a single type of fruit.

There is no limit on the amount of fruit each basket can hold.

Starting from any tree of your choice, you must pick exactly one fruit from every tree (including the start tree) while moving to the right. 
The picked fruits must fit in one of your baskets.

Once you reach a tree with fruit that cannot fit in your baskets, you must stop.
Given the integer array fruits, return the maximum number of fruits you can pick.


"""
fruits = [1,2,1,3]

k=2

left = 0
max_length = 0
new = {}

for right in range(len(fruits)):

    new[fruits[right]] = new.get(fruits[right], 0) + 1 #1:0 2:1 3:1

    while len(new) > k: # 3>2

        new[fruits[left]] -= 1 # remove = 1:2 -> 1

        if new[fruits[left]] == 0: # 
            del new[fruits[left]]

        left += 1 #1

    current_length = right - left + 1 # 

    max_length = max(max_length, current_length) #2

print(max_length)