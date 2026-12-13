class Solution:
    def replaceDigits(self, s: str) -> str:
        temp =[0]*len(s)

        for i in range(len(s)):
            if i%2!=0:
                temp[i] = chr(ord(s[i-1])+int(s[i]))
            else:
                temp[i] = s[i]
        return ''.join(temp)

        