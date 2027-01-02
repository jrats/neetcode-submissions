class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        # n = len(nums)
        # i = 0
        # j = n - 1

        # while i<=j:
        #     if nums[i] == val:
        #         nums[i] = nums[j]
        #         j -= 1
        #     else:
        #         i += 1
        # return i

        # k = 0

        # for i in range(len(nums)):
        #     if nums[i] != val:
        #         nums[k] = nums[i]
        #         k+=1
        # return k

        n = len(nums)
        i = 0
        while i<n:
            if nums[i] == val:
                nums.pop(i)
                n-=1
            else:
                i+=1
        return i




                       


            

