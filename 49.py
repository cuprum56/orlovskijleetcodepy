from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        d = defaultdict(list)
        
        for s in strs:
            sor = ''.join(sorted(s))
            d[sor].append(s)
        r = list(d.values())
        
        return r
