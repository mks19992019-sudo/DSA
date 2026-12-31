class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        c1 = edges[0][0]
        c2 = edges[0][1]
        center = c1

        for i in edges:
            if c1 in i:
                center = c1
            else:
                center = c2
        return center




        