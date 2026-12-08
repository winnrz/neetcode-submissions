class MedianFinder:
    def __init__(self):
        self.low = []  # max heap
        self.high = []  # min heap

    def addNum(self, num: int) -> None:
        heapq.heappush(self.low, -1 * num)

        if (self.low and self.high) and -1 * self.low[0] > self.high[0]:
            heapq.heappush(self.high, -1 * heapq.heappop(self.low))

        if len(self.low) - len(self.high) >= 2:
            heapq.heappush(self.high, -1 * heapq.heappop(self.low))
        
        elif len(self.high) > len(self.low):
            heapq.heappush(self.low, -1 * heapq.heappop(self.high))

    def findMedian(self) -> float:
        if len(self.low) == len(self.high):
            return (-self.low[0] + self.high[0]) / 2

        return -self.low[0]
        
        


