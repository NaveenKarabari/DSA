class Solution:
    def longestPalindrome(self, s: str) -> int:
        a = {}

        for i in s:
            if i in a:
                a[i] += 1
            else:
                a[i] = 1

        result = 0
        odd = False

        for i in a:
            if a[i] % 2 == 0:
                result += a[i]
            else:
                result += a[i] - 1
                odd = True

        if odd:
            result += 1

        return result