class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # for i in range(len(nums)):
        #     for j in range(i+1, len(nums)):
        #         if nums[i] + nums[j] == target:
        #             return [i,j]

        h_map = {target-nums[j]: j for j in range(len(nums))}

        for i in range(len(nums)):
            if nums[i] in h_map.keys() and i != h_map[nums[i]]:
                return [i, h_map[nums[i]]]

        

            

