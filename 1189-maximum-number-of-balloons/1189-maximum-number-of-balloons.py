class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:

        h = {}

        for i in text:
            if i in h:
                h[i] += 1
            else:
                h[i] = 1

        return min(
            h.get('b', 0),
            h.get('a', 0),
            h.get('l', 0) // 2,
            h.get('o', 0) // 2,
            h.get('n', 0)
        )