"""
Given an array of strings strs, group the anagrams together. You can return the answer in any order.
"""

strs = ["eat", "tea", "tan", "ate", "nat", "bat"]

groups = {}

for word in strs:

    key = "".join(sorted(word)) # key="aet"

    if key not in groups:
        groups[key] = [] # 

    groups[key].append(word) # ["eat","tea",ate] [nat,ant,] [bat]

print(list(groups.values()))