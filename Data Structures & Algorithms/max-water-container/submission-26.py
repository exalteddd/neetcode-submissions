class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left,right = 0,len(heights) - 1
        mid = int((len(heights) - 1)/2)
        maxi = 0


        while left < right:
            area = (right - left) * min(heights[right],heights[left])
            maxi = max(maxi,area)
            if heights[left + 1] > heights[left] and (right - left - 1) * min(heights[right],heights[left + 1]) > area:
                left += 1
            elif heights[right - 1] > heights[right] and (right - left - 1) * min(heights[right-1],heights[left]) > area:
                right -= 1
            elif heights[left] > heights[right]:
                right -= 1
            else:
                left += 1
        area = (right - left) * min(heights[right],heights[left])
        print(right,left)
        maxi = max(maxi,area)
        return maxi


        