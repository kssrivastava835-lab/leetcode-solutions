import heapq

class MedianFinder:

    def __init__(self):
        self.left = []   # Max Heap
        self.right = []  # Min Heap

    def addNum(self, num):

        # Insert into left heap
        heapq.heappush(self.left, -num)

        # Move largest element from left to right
        largest = -heapq.heappop(self.left)
        heapq.heappush(self.right, largest)

        # Balance both heaps
        if len(self.right) > len(self.left):
            smallest = heapq.heappop(self.right)
            heapq.heappush(self.left, -smallest)

    def findMedian(self):

        if len(self.left) > len(self.right):
            return -self.left[0]

        return (-self.left[0] + self.right[0]) / 2.0