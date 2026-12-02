class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        h = {}
        n = {}

        for i in s:
            if i in h:
                h[i] += 1
            else:
                h[i] = 1

        for i in t:
            if i in n:
                n[i] += 1
            else:
                n[i] = 1

        return h == n