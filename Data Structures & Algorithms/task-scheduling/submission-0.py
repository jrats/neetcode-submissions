class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        freq = {}
        for task in tasks:
            freq[task] = freq.get(task, 0) + 1

        max_freq = max(freq.values())

        max_count = sum( 1 for count in freq.values()
                        if count == max_freq)

        return max(len(tasks), (max_freq - 1) * (n+1) + max_count)
