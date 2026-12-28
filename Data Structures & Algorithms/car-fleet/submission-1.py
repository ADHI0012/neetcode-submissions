class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        time = []
        n = len(position)
        combined = sorted(list(zip(position, speed)), reverse=True)
        position = [i[0] for i in combined]
        speed = [i[1] for i in combined]


        for i in range(n):
            t = (target - position[i]) / speed[i]
            time.append(t)

        fleet_time = time[0]
        fleets = 1

        for i in range(1, n):
            if time[i] > fleet_time:
                fleets += 1
                fleet_time = time[i]
                
        
        return fleets
