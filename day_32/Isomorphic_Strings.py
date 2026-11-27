"""
Given two strings s and t, determine if they are isomorphic.

Two strings s and t are isomorphic if the characters in s can be replaced to get t.

All occurrences of a character must be replaced with another character while preserving the order of characters.
No two characters may map to the same character, but a character may map to itself.
"""

s = "egg"
t = "add"

mapST , mapTS = {} ,{}

for i in range(len(s)): #0

    c1 = s[i] # e
    c2 = t[i] # a

    if ((c1 in mapST and mapST[c1] != c2) or (c2 in mapTS and mapTS[c2] != c1)):
        

        print(False)
        break

    mapST[c1] = c2 # mapST[e] = a
    mapTS[c2] = c1 # mapST[a] = e
else:

    print(True)



