class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        n = {}
        h = {}

        for i in ransomNote:
            if i in n:
                n[i] += 1
            else:
                n[i] = 1

        for i in magazine:
            if i in h:
                h[i] += 1
            else:
                h[i] = 1

        for i in n:
            if i not in h or n[i] > h[i]:
                return False

        return True