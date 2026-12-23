class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:


        # distance = {[x1,y1]: (sqrt((x1 - 0)**2 + (y1 - 0)**2)) for x1, y1 in points}
        # heap = []
        # for dis in distance.values():
        #     heapq.heappush(heap, dis)

        #     if len(heap) > k:
        #         heapq.heappop(heap)

        # return [k for k,v in distance where v ]

        heap = []

        for x,y in points:
            dis = x**2 + y**2

            heapq.heappush(heap, (-dis, x, y))

            if len(heap)>k:
                heapq.heappop(heap)

        return [[x,y] for _, x, y in heap]
        





        