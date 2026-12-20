class Solution(object):
    def reorganizeString(self, s):
        freq = Counter(s)
        max_freq = max(freq.values())
        if max_freq > (len(s) + 1) // 2:
            return ""

        heap = [(-count,char) for char , count in freq.items()]
        heapq.heapify(heap)

        result = []
        prev_freq = 0
        prev_char = ""

        while heap:
            count,char = heapq.heappop(heap)
            result.append(char)

            if prev_freq < 0:
                heapq.heappush(heap,(prev_freq,prev_char))
                
            prev_freq = count + 1
            prev_char  = char

        return "".join(result)

        