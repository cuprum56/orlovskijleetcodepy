class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) > len(t):
            st = s
        else: st = t
        for sym in st:
            if (s.count(sym) != t.count(sym)):
                return False
        return True