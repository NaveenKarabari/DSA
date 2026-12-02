class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        a = {}

        for i in nums:
            if i in a:
                a[i] += 1
            else:
                a[i] = 1

        b = sorted(a, key=a.get, reverse=True)

        return b[:k]