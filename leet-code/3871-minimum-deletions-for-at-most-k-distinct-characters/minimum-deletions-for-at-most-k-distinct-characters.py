
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = {}
        n = len(s)
        for c in s:
            freq[c] = freq.get(c,0) +1

        if len(freq) <= k:
            return 0

        else:
            sort_freq = sorted(freq.values())
            return sum(sort_freq[:-k])








       
        