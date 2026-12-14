class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        disLeft = []
        sortedPos = []
        numFleets = 0 

        for i in range(len(position)):
            sortedPos.append((position[i], speed[i]))
        
        sortedPos.sort()
        for j in range(len(position)):
            dis = (target - sortedPos[j][0]) / sortedPos[j][1]
            disLeft.append(dis)
        
        lastFleetTime = 0
        k = len(disLeft) - 1
        while (k >= 0):
            if disLeft[k] <= lastFleetTime:
                pass
            else:
                lastFleetTime = disLeft[k]
                numFleets += 1

            k -= 1
        return numFleets
        


