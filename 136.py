class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        sn = list(set(nums))
        for num in nums:
            if nums.count(num) == sn.count(num):
                return num