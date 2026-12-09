class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        print(nums)
        rs = []


        for idx in range(len(nums)):
            tg = -(nums[idx])
            left,right = 0,len(nums) - 1
            while left < right:
                if idx == left:
                    left += 1
                if idx == right:
                    right -= 1
                if left == right:
                    break
                
                if nums[left] + nums[right] > tg:
                    right -= 1
                elif nums[left] + nums[right] < tg:
                    left += 1
                else:
                    found = False
                    ns = [nums[left],nums[right],nums[idx]]
                    ns.sort()
                    if ns not in rs:
                        rs.append(ns)
                    left += 1
        return rs

        # [-4, -1, -1, 0, 1, 2]
        # tg = 1
        # -4 + 2 = -2 < 1, left += 1
        # -1 + 2 = 1 == 1,