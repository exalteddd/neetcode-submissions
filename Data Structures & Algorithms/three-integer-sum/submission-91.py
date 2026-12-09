class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        rs = []


        for idx in range(len(nums)):
            tg = -(nums[idx])
            left,right = idx + 1,len(nums) - 1
            if idx > 0 and nums[idx] == nums[idx - 1]:
                continue
            while left < right:
                if nums[left] + nums[right] > tg:
                    right -= 1
                elif nums[left] + nums[right] < tg:
                    left += 1
                else:
                    rs.append([nums[idx],nums[left],nums[right]])
                    left += 1
                    right -= 1
                    while nums[right] == nums[right + 1] and left < right:
                        right -= 1
        return rs
