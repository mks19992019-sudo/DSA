class Solution:
    def shiftingLetters(self, s: str, shifts: list[int]) -> str:
        total = sum(shifts)%26
        ans = ''

        for i in range(len(s)):
            val = chr((ord(s[i])-ord('a')+total)%26 +ord('a'))
            
            total = (total - shifts[i]) %26
            
                       
            ans = ans + val
            
        return ans

        