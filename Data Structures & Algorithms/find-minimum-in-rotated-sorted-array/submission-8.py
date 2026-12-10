class Solution:
    def findMin(self, nums: List[int]) -> int:
        l,r = 0,len(nums) - 1
        cand = 1001
        while l <= r:
            mid = (l + r) // 2
            if nums[l] <= nums[mid]:
                cand = min(cand,nums[l])
                l = mid + 1
            elif nums[r] >= nums[mid]:
                cand = min(cand,nums[mid])
                r = mid - 1
        return cand
        # 5 0 1 2 3 4 

        