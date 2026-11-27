"""
Write a function to find the longest common prefix string amongst an array of strings.

If there is no common prefix, return an empty string "".
"""

strs = ["flower","flow","flight"]

res = ""

for i in range(len(strs[0])): # len(strs [flower]) = 6 ; 0,1,2

    for s in strs: # flower

        if i == len(s) or s[i] != strs[0][i]: # 2==4 or flight != flower[1]

            print(res)
            exit()
    
    res += strs[0][i] # res=fl

else:

    print(res)