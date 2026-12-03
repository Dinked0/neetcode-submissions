class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        ans = [0] * len(temperatures)
        st = []
        for i, t in enumerate(temperatures):
            while st and t > st[-1][1]:
                stackInd, stackT = st.pop()
                ans[stackInd] = (i - stackInd)
            st.append([i,t])
        return ans