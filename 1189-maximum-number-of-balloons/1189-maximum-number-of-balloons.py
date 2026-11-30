class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        d = defaultdict(int)

        for i in text:
            d[i] += 1
        
        m = float(inf)

        for c in "balon":
            if c == "l" or c == "o":
                m = min(d[c]//2, m)
            else:
                m = min(d[c], m)
        
        return m