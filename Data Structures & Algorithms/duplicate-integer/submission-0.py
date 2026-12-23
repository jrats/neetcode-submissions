class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # unique = set(nums)

        # return (len(unique) != len(nums))

        un = set()

        for num in nums:
            if num in un:
                return True
            un.add(num)
        return False