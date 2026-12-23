class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:

        graph = defaultdict(list)

        for (ui, vi, ti) in times:
            graph[ui].append((vi, ti))

        time = [float('inf')] * (n +1)
        time[k] = 0

        heap = [(0, k)]

        while heap:
            t, node = heapq.heappop(heap)

            if t>time[node]:
                continue

            for nei, weight in graph[node]:
                new_time = t + weight

                if new_time < time[nei]:
                    time[nei] = new_time
                    heapq.heappush(heap, (new_time, nei))

        ans = max(time[1:])

        return ans if ans != float("inf") else -1


        