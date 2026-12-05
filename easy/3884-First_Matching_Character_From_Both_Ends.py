class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n = len(s)
        array = []
        for i in range(n):
            if s[i] == s[n-i-1]:
                array.append(i)
                
        if array:
            return min(array)
        else:
            return -1