class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        res = []
        for num in set(nums1):
            if num in set(nums2):
                res.append(num)
        return res