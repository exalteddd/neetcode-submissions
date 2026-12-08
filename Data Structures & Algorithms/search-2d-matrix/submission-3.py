class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        ms = []
        for nums in matrix:
            for num in nums:
                ms.append(num)

        l,r = 0, len(ms) - 1

        while l <= r:
            m = (l + r) // 2
            if ms[m] < target:
                l = m + 1
            elif ms[m] > target:
                r = m - 1
            else:
                return True
        return False
            
        