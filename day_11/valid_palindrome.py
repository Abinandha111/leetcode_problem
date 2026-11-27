"""
A phrase is a palindrome if, after converting all uppercase letters into lowercase letters and removing all non-alphanumeric characters, 
it reads the same forward and backward. Alphanumeric characters include letters and numbers.

Given a string s, return true if it is a palindrome, or false otherwise.
"""

s="1madam1"

new=""

for ch in s.lower():
    if ch.isalnum():
        new+=ch

reverse = new[::-1]

if new == reverse:

    print(True)

else:

    print(False)

