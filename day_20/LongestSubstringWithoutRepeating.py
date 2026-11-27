"""
Given a string s, find the length of the longest substring without duplicate characters.
"""

s = "abcabcbb"
        
new = []

max_length = 0

for i in s: # abcabcbb

    while i in new: # f,f,f,t,t,t
        new.pop(0) # remove first element   [b]

    new.append(i) # new=[b]

    max_length = max(max_length,len(new)) # 3

print(max_length)
