class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        if numRows == 1:
            return [[1]]
        
        r = [[1], [1, 1]]
        
        for row in range(2, numRows):
            prev = r[-1]
            new = [1]
            
            for i in range(len(prev) - 1):
                new.append(prev[i] + prev[i + 1])
            
            new.append(1)
            r.append(new)
        
        return r