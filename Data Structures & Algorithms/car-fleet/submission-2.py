class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pair = list(zip(position, speed))
        pair.sort(reverse=True)
        time = []
        for i in range(len(speed)):
            x = float(target - pair[i][0]) / float(pair[i][1])
            if not time or (time[-1] < x):
                time.append(x)
        cnt = len(time)

        
        return cnt