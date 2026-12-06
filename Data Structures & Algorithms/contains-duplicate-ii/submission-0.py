class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        mp = {}
        for i in range(len(nums)):
            if nums[i] in mp:
                mp[nums[i]].append(i)
            else:
                mp[nums[i]] = [i]
        for key in mp:
            for i in range(len(mp[key])-1):
                if mp[key][i+1] - mp[key][i] <= k:
                    return True
        return False

        