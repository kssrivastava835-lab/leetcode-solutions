class Solution(object):
    def lastStoneWeight(self, stones):
        max_heap = []
        for stone in stones:
            heapq.heappush(max_heap,-stone)

        while len(max_heap) > 1:
            first = -heapq.heappop(max_heap)
            second = -heapq.heappop(max_heap)

            if first != second:
                remaining = first - second
                heapq.heappush(max_heap,-remaining)
        
        if len(max_heap) == 0:
            return 0

        return -heapq.heappop(max_heap)


        
