class Solution:
    def isValid(self, s: str) -> bool:
        mp = []
        for cha in s:
            if cha == "(" or cha == "[" or cha == "{":
                mp.append(cha)
                print(mp)
            else:
                if len(mp) == 0:
                    return False
                if cha == ")" and mp[-1] == "(":
                    mp.pop()
                elif cha == "}" and mp[-1] == "{":
                    mp.pop()
                elif cha == "]" and mp[-1] == "[":
                    mp.pop()
                else:
                    print('hi',cha,mp)
                    return False
        if len(mp) == 0:
            return True
        return False
        