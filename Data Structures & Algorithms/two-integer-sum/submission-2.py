class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hTable = {}
        for i in range(len(nums)):
            diff = target - nums[i]
            if diff in hTable.keys():
                return [hTable[diff], i]
            hTable[nums[i]] = i
        return []


        