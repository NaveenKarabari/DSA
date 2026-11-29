class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        count = 0
        candidate = 0

        for i in nums:
            if count == 0:
                candidate = i

            if candidate == i:
                count += 1
            else:
                count -= 1

        return candidate