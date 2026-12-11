class Solution:
    def findMinimumOperations(self, s1: str, s2: str, s3: str) -> int:
        n1 = len(s1)
        n2 = len(s2)
        n3 = len(s3)
        operation = 0

        minimum = min(n1,n2,n3)
        temp =0


        for i in range(minimum):
            if s1[i] == s2[i] == s3[i]:
                temp +=1
            else:
                break
        if temp is 0:
            return -1

            
        
        total_operation = (n1-temp)+(n2-temp)+(n3-temp)
        return total_operation

        
        



        