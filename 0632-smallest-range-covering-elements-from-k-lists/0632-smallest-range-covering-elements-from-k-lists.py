
import heapq

class Solution:
    def smallestRange(self, nums):
        min_heap = []
        current_max = float("-inf")

        for i in range(len(nums)):
            value = nums[i][0]
            heapq.heappush(min_heap, (value, i, 0))
            current_max = max(current_max, value)

        best_range = [min_heap[0][0], current_max]

        while True:
            current_min, list_idx, element_idx = heapq.heappop(min_heap)

            if (
                current_max - current_min < best_range[1] - best_range[0]
                or (
                    current_max - current_min == best_range[1] - best_range[0]
                    and current_min < best_range[0]
                )
            ):
                best_range = [current_min, current_max]

            next_idx = element_idx + 1

            if next_idx == len(nums[list_idx]):
                break

            next_value = nums[list_idx][next_idx]
            current_max = max(current_max, next_value)

            heapq.heappush(
                min_heap,
                (next_value, list_idx, next_idx)
            )

        return best_range
