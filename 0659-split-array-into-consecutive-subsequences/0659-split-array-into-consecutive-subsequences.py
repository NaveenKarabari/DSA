from collections import Counter

class Solution:
    def isPossible(self, nums: list[int]) -> bool:
        count = Counter(nums)
        need = Counter()
        for value in nums:
            if count[value] == 0:
                continue
            count[value] -= 1
            if need[value] > 0:
                need[value] -= 1
                need[value + 1] += 1
            elif count[value + 1] > 0 and count[value + 2] > 0:
                count[value + 1] -= 1
                count[value + 2] -= 1
                need[value + 3] += 1
            else:
                return False
        return True