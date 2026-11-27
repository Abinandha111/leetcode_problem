"""
You are given a string s and an integer k. 
You can choose any character of the string and change it to any other uppercase English character.
You can perform this operation at most k times.

Return the length of the longest substring containing the same letter you can get after performing the above operations.

"""
s = "AABABBA"
k=1



left = 0
max_length = 0
max_freq = 0
new = {}

for right in range(len(s)): #0

    new[s[right]] = new.get(s[right], 0) + 1 # A:1

    max_freq = max(max_freq, new[s[right]]) # (0,1) 1,

    while (right - left + 1) - max_freq > k: # 1-1=0>1

        new[s[left]] -= 1

        left += 1

    current_length = right - left + 1

    max_length = max(max_length, current_length)

print(max_length)