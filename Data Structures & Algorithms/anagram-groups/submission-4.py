class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = {}
        for st in strs:
            count = [0] * 26
            for ch in st:
                count[ord(ch) - ord('a')] += 1
            if tuple(count) not in res:
                res[tuple(count)] = [st]
            else:
                res[tuple(count)].append(st)
        return list(res.values())

        