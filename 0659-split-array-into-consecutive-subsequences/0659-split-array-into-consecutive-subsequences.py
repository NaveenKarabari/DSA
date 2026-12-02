class Solution:
    def isPossible(self, nums: list[int]) -> bool:

        count = {}
        end = {}

        for i in nums:
            count[i] = count.get(i, 0) + 1

        for i in nums:

            if count[i] == 0:
                continue

            if end.get(i - 1, 0) > 0:
                end[i - 1] -= 1
                end[i] = end.get(i, 0) + 1

            elif count.get(i + 1, 0) > 0 and count.get(i + 2, 0) > 0:
                count[i + 1] -= 1
                count[i + 2] -= 1
                end[i + 2] = end.get(i + 2, 0) + 1

            else:
                return False

            count[i] -= 1

        return True