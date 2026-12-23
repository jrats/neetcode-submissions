class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # d = defaultdict(int)
        # for num in nums:
        #     d[num] += 1
        # sorted_d = dict(sorted(d.items(), key=lambda item: item[1], reverse=True))
        # first_two = list(sorted_d.keys())[:k]
        # return first_two

        d = defaultdict(int)
        for num in nums:
            d[num] += 1

        buckets = [[] for _ in range(len(nums) + 1)]

        for num, freq in d.items():
            buckets[freq].append(num)

        result = []

        for freq in range(len(nums), 0,-1):
            for num in buckets[freq]:
                result.append(num)

                if len(result) == k:
                    return result