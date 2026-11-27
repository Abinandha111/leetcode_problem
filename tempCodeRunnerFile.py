for i in range(len(haystack)+1-len(needle)):

    if haystack[i:i+len(needle)] == needle:

        print(i)
        break

    else:

        print(-1)