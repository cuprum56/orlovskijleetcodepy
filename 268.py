class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        nums.sort()
        for i in range(1, len(nums)):
            if nums[i] - 1 != nums[i - 1]:
                return nums[i] - 1
        if nums[0] == 0:
            return nums[-1] + 1
        else:
            return 0