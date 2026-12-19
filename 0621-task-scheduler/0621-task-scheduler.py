class Solution(object):
    def leastInterval(self, tasks, n):
        freq = {}
        for task in tasks:
            freq[task] = freq.get(task,0) + 1

        maxFreq = max(freq.values())
        maxCount = 0

        for count in freq.values():
            if count == maxFreq:
                maxCount += 1

        result = (maxFreq - 1) * (n + 1) + maxCount

        return max(result,len(tasks))

        