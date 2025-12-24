class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        nums = nums1[:m]
        for num in nums2:
            nums.append(num)
        nums.sort()
        for i in range(m + n):
            nums1[i] = nums[i]