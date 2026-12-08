class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack = [] # t
        traffic = list(zip(position, speed))

        traffic = sorted(traffic, key = lambda x:  x[0], reverse = True)

        for v in traffic:
            d = target - v[0]
            t = d / v[1]

            # new fleet only if slower than fleet ahead
            if not stack or t > stack[-1]:
                stack.append(t)
        
        return len(stack)


        