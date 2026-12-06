class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        mp = {}
        for i in range(len(nums)):
            mp[(i + k) % len(nums)] = nums[i]
        print(mp)
        for key in mp:
            nums[key] = mp[key]
        # new position = index + k mod len + 1
        


        