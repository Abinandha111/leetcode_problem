s = "PAYPALISHIRING"

numRows=2

if numRows==1:
    print(s)

else:

    res = ""

    for r in range(numRows):

        increment = 2*(numRows-1)

        for i in range(r,len(s),increment):

            res += s[i]

            if r>0 and r<numRows-1 and 1+increment-2*r<len(s):

                res += s[1+increment-2*r]

    print(res)

