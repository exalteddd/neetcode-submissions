class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        uniq = list(set(nums))

        for num in nums:
            if num in freq:
                freq[num] += 1
            else:
                freq[num] = 1

        uniq.sort(key = lambda x: freq[x],reverse=True)
        result = []
        for i in range(k):
            result.append(uniq[i])
        return result

        
        # freq map
        # unique _ nums

        # make a freq map
        # for item in freq map, append to unique nums
        # [1,2,3]
        # lambda x: freq map[x]

        # result
        # for i in range k, append num to result


