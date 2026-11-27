"""
Given two strings needle and haystack, return the index of the first occurrence of needle in haystack,
or -1 if needle is not part of haystack.
"""

haystack = "sadbutsad" #9
needle = "sad"#3

if needle == "":
    print(0)

for i in range(len(haystack) +1 - len(needle)): #  10 - 3 = 7

    if haystack[i:i+len(needle)] == needle: # [0:3] => sad = sad 

        print(i)
        break

else:
    print(-1)



