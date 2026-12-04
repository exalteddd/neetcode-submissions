class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n = len(heights)
        r = n -1
        l = 0
        area = 0
        maxi = False

        while not maxi:
            w = r - l
            h = min(heights[l],heights[r])
            area = max(area, w * h)

            if heights[r] < heights[l]:
                r -= 1
            elif heights[r] > heights[l]:
                l += 1
            else:
                r -= 1
            
            if r == l:
                maxi = True

        return area