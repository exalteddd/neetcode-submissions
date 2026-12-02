class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:

        st = []
        rs = [0] * len(temperatures)
        st.append([temperatures[0],0])
        for i in range(len(temperatures)):
            while st and temperatures[i] > st[-1][0]:
                idx1 = st[-1][1]
                rs[idx1] = i - idx1
                st.pop()
            st.append([temperatures[i],i])
        return rs
            

