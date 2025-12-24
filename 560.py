from collections import defaultdict

class Solution:
    def subarraySum(self, nums: list[int], k: int) -> int:
        ps = 0
        c = 0
        sums = defaultdict(int)
        sums[0] = 1
        
        for num in nums:
            ps += num
            c += sums[ps - k]
            sums[ps] += 1
        
        return c