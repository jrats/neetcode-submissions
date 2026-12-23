class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # nums.sort(reverse= True)
        # return nums[k-1]
        heap = []

        for num in nums:
            heapq.heappush(heap, num)

            if len(heap)> k:
                heapq.heappop(heap)

        return heap[0]


        