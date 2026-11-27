"""
Given a pattern and a string s, find if s follows the same pattern.

Here follow means a full match, such that there is a bijection between a letter in pattern and a non-empty word in s. Specifically:

Each letter in pattern maps to exactly one unique word in s.
Each unique word in s maps to exactly one letter in pattern.
No two letters map to the same word, and no two words map to the same letter.
"""

pattern = "abba"
s = "dog cat cat dog"

words = s.split() # "dog" ," cat" , "cat" ,"dog"
if len(pattern) != len(words): 

    print(False)

else:

    char_to_word={}
    word_to_char={}

    for i in range(len(pattern)):

        char = pattern[i]
        word = words[i]

        if char in char_to_word: # a 

            if char_to_word[char] != word:
                print(False)
                break

        elif word in word_to_char:
            print(False)
            break

        else:

            char_to_word[char] = word # a:dog
            word_to_char[word] = char
    else:

        print(True)






