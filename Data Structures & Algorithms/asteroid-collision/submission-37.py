class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        st = []
        for ast in asteroids:
            if len(st) == 0:
                st.append(ast)
            elif st and (ast < 0 and st[-1] > 0):
                cur = st[-1]
                while st and cur > 0 and abs(ast) >= cur:
                    if abs(ast) >= cur:
                        st.pop()
                        if abs(ast) == cur:
                            break
                    if st: cur = st[-1]
                print(cur)
                if abs(ast) > cur:
                    st.append(ast)
            else:
                st.append(ast)
        return st
                




        