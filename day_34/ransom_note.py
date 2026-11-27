"""
Given two strings ransomNote and magazine, return true if ransomNote can be constructed by using the letters from magazine and false otherwise.

Each letter in magazine can only be used once in ransomNote.
"""

ransomNote = "aa"
magazine = "aab"

count = {}

for i in magazine: # a,a,b

    if i in count: 

        count[i] +=1 #a:2

    else:

        count[i] = 1 #a:1,b:1

for i in ransomNote: # a,a

    if i in count and count[i]>0: # a in count and count[a]>0  ;a = 2; 

        count[i] -=1 # a:0

    else:

        print(False)
        break
else:

    print(True)