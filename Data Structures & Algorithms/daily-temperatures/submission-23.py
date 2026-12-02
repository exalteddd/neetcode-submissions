class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:

        st = []
        rs = [0] * len(temperatures)
        st.append([temperatures[0],0])
        for idx,tmp in enumerate(temperatures):
            while st and tmp > st[-1][0]:
                idx1 = st[-1][1]
                rs[idx1] = idx - idx1
                st.pop()
            st.append([tmp,idx])
        return rs
            

