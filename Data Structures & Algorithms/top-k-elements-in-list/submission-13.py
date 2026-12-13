class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = [[]] * (len(nums) +1)
        rs = []

        mp = {}

        for num in nums:
            if num in mp:
                mp[num] += 1
            else:
                mp[num] = 1
        for key in mp:
            if freq[mp[key]]:
                freq[mp[key]].append(key)
            else:
                freq[mp[key]] = [key]
        for i in range(len(freq)-1,0,-1):
            if freq[i]:
                for val in freq[i]:
                    if len(rs) < k:
                        rs.append(val)
        return rs
        