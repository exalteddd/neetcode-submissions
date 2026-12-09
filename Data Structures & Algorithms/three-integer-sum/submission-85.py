class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        print(nums)
        rs = []
        ids = set()


        for idx in range(len(nums)):
            tg = -(nums[idx])
            left,right = idx + 1,len(nums) - 1
            if nums[idx] > 0:
                break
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
                    while nums[left] == nums[left - 1] and left < right:
                        left += 1
        return rs

        # [-4, -1, -1, 0, 1, 2]
        # tg = 1
        # -4 + 2 = -2 < 1, left += 1
        # -1 + 2 = 1 == 1,