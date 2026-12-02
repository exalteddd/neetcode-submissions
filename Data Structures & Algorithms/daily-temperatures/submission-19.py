class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:

        st = []
        rs = [0] * len(temperatures)
        st.append([temperatures[0],0])
        for idx,tmp in enumerate(temperatures):
            if tmp < st[-1][0]:
                st.append([tmp,idx])
            if tmp >= st[-1][0]:
                while len(st) > 0 and tmp > st[-1][0]:
                    if tmp >= st[-1][0]:
                        idx1 = st[-1][1]
                        rs[idx1] = idx - idx1
                        st.pop()
                st.append([tmp,idx])
        return rs
            

