class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        mp = {}
        for j in range(len(nums)):
            mp[nums[j]] = j


        for i in range(len(nums)):
            lk = target - nums[i]
            if lk in mp and mp[lk] != i:
                return [i,mp[lk]]
        