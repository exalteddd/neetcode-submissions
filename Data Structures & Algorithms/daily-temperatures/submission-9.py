class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:

        st = []
        rs = [0] * len(temperatures)
        for idx,tmp in enumerate(temperatures):
            if len(st) == 0:
                st.append([tmp,idx])
            if tmp < st[-1][0]:
                st.append([tmp,idx])
            if tmp >= st[-1][0]:
                while len(st) > 0 and tmp > st[-1][0]:
                    if tmp >= st[-1][0]:
                        idx1 = st[-1][1]
                        print(idx1)
                        rs[idx1] = idx - idx1
                        st.pop()
                st.append([tmp,idx])
        return rs
            

