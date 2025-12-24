from collections import Counter

class Solution:
    def firstUniqChar(self, s: str) -> int:
        counter = Counter(s).most_common()
        ind = [s.index(arr[0]) for arr in counter if arr[1] == 1]
        if len(ind) == 0:
            return -1
        

        return min(ind)