class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        traffic = []
        stack = []

        for p in position:
            traffic.append([p])
        
        for i, s in enumerate(speed):
            traffic[i].append(s)

        traffic = sorted(traffic, key=lambda x: x[0], reverse = True)

        for car in traffic:
            t = (target - car[0]) / car[1]

            while not stack or t > stack[-1]:
                stack.append(t)

        return len(stack)


