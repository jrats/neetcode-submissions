class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # zeros = nums.count(0)
        # if zeros >= 2:
        #     return [0]*len(nums)
        # pro = 1
        # for num in nums:
        #     if num != 0:
        #         pro *= num
        # res = []
        # for num in nums:
        #     if zeros == 1:
        #         res.append(pro if num==0 else 0)
        #     else:
        #         res.append(pro//num)
        # return res

        n = len(nums)
        res = [1] * n

        prefix = 1
        for i in range(n):
            res[i] = prefix
            prefix *= nums[i]
        suffix = 1
        for i in range(n-1, -1, -1):
            res[i] *= suffix
            suffix *= nums[i]
        return res
