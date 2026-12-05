class Solution:
    def resultingString(self, s: str) -> str:
        ans = ''
        stack =[]

        for ch in s:
            if len(stack)==0:
                stack.append(ch)
            else:
                peek = stack[-1]
                if ord(peek) == ord(ch)-1 or ord(peek) ==ord(ch)+1 or ord(peek) == ord(ch)+25 or ord(peek)+25 ==ord(ch):
                    stack.pop()
                else:
                    stack.append(ch)
        while stack:
            e = stack.pop()
            ans = e + ans

        return ans


            

            



                


            


            

        