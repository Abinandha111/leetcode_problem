"""
Given two strings s and t, return true if t is an anagram of s, and false otherwise.
"""

s = "listen"
t = "silent"

if len(s)!=len(t):

    print(False)
    

else:

    count = {}

    for ch in s:

        count[ch] = count.get(ch,0) +1 # l:1,i:1,s:1,t:1,e:1,n:1

    for ch in t:

        if ch not in count or count[ch]==0: # s in count 

            print(False)

        count[ch]-=1 

    print(True)