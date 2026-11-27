"""
Given two strings s and p, 
return an array of all the start indices of p's anagrams in s. 
You may return the answer in any order.
"""

s = "cbaebabacd"
p = "abc"

if len(p) > len(s):
    print([])

left = 0
result = []

p_count = {}
window = {}

for ch in p:
    p_count[ch] = p_count.get(ch, 0) + 1 # a:1,b:1,c:1

for right in range(len(s)):

    window[s[right]] = window.get(s[right], 0) + 1 #c:1,b:1

    if right - left + 1 > len(p):

        window[s[left]] -= 1

        if window[s[left]] == 0:
            del window[s[left]]

        left += 1

    if window == p_count: 
        result.append(left) #

print(result)