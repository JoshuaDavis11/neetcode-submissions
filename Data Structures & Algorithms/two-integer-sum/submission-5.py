class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        storedValueAndIndicie = {}

        for i in range(len(nums)):
            difference = target - nums[i]
            if difference in storedValueAndIndicie:
                return [storedValueAndIndicie[difference],i]
            storedValueAndIndicie[nums[i]] = i