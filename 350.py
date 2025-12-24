class Solution:
    def intersect(self, nums1: list[int], nums2: list[int]) -> list[int]:
        r = []
        for num in set(nums1 + nums2):
            for i in range(min(nums1.count(num), nums2.count(num))):
                r.append(num)
        return r