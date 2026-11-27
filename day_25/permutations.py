"""
Given two strings s1 and s2, return true if s2 contains a permutation of s1, or false otherwise.

In other words, return true if one of s1's permutations is the substring of s2.
"""
s1 = "ab"
s2 = "eidbaooo"


if len(s1) > len(s2):
    print(False)

else:

    left = 0
    s1_count = {}
    window = {}
    # found=False

    for ch in s1:
        s1_count[ch] = s1_count.get(ch, 0) + 1

    for right in range(len(s2)):

        window[s2[right]] = window.get(s2[right], 0) + 1

        if right - left + 1 > len(s1):

            window[s2[left]] -= 1

            if window[s2[left]] == 0:
                del window[s2[left]]

            left += 1

        if window == s1_count:
            print(True)
            break

    else:
        print(False)

