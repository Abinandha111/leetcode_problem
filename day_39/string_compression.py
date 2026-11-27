"""
Given an array of characters chars, compress it using the following algorithm:

Begin with an empty string s. For each group of consecutive repeating characters in chars:

If the group's length is 1, append the character to s.
Otherwise, append the character followed by the group's length.
The compressed string s should not be returned separately, but instead, 
be stored in the input character array chars. 
"""

chars = ["a","a","b","b","c","c","c"]

i=0
write=0 

while i<len(chars): # 0 

    char = chars[i] # a,b,c

    count = 0

    while i<len(chars) and chars[i] == char: 

        count +=1 # 3
        i +=1 # 7

    chars[write] = char # chars[0] = a

    write +=1 # 5

    if count > 1: # 3> 1

        for digit in str(count): #  digit = "3"
            chars[write] = digit # chars[5] = "3"

            write +=1 # 6

print(write)
