class Solution(object):
    def findMaximizedCapital(self, k, w, profits, capital):
        min_heap = []
        max_heap = []
        for c,p in zip(capital,profits):
            heapq.heappush(min_heap,(c,p))

        for _ in range(k):
            while min_heap and min_heap[0][0] <= w:
                c,p = heapq.heappop(min_heap)
                heapq.heappush(max_heap,-p)

            if not max_heap:
                break

            w += -heapq.heappop(max_heap)

        return w

            
