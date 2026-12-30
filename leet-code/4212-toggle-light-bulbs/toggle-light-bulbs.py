class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        ans = []
        memo ={}
    
        for i in bulbs:
            memo[i] = memo.get(i,0)+1
        for k,v in memo.items():
            if v%2!=0:
                ans.append(k)
                
        
        return sorted(ans)

        

        