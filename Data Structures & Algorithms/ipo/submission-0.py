class Solution:
    def findMaximizedCapital(self, k: int, w: int, profits: List[int], capital: List[int]) -> int:
        minHeap = list(zip(capital, profits))
        heapq.heapify(minHeap)

        maxHeap = []

        for _ in range(k):
            # Move all affordable projects into maxHeap
            while minHeap and minHeap[0][0] <= w:
                c, p = heapq.heappop(minHeap)
                heapq.heappush(maxHeap, -p)

            # No affordable projects remaining
            if not maxHeap:
                return w

            # Complete the most profitable project
            w += -heapq.heappop(maxHeap)

        return w