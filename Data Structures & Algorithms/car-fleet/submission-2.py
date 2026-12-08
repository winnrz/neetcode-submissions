class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        traffic = []
        stack = []

        traffic = list(zip(position, speed))

        traffic = sorted(traffic, key=lambda x: x[0], reverse = True)

        for car in traffic:
            t = (target - car[0]) / car[1]

            while not stack or t > stack[-1]:
                stack.append(t)

        return len(stack)


