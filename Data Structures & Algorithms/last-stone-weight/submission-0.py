class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stones = [-stone for stone in stones]
        heapq.heapify(stones)

        while len(stones) > 1:
            max1 = -heapq.heappop(stones)
            max2 = -heapq.heappop(stones)
            heapq.heapify(stones)
            if max1 != max2:
                heapq.heappush(stones,-(max1 - max2))
            

        return -stones[0] if stones else 0


        