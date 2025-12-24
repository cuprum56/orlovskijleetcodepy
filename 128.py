class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        m = 0
        c = 1
        s = set(nums)
        for num in s:
            if num - 1 not in s:
                c = 1
                n = num + 1
                while n in s:
                    n += 1
                    c += 1
            m = max(m, c)
        return m