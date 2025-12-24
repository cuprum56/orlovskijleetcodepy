class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        s = set(nums)
        return [num for num in range(1, len(nums) + 1) if num not in s]