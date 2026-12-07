class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        adder = {}
        
        for n in range(0, len(nums)):
            if target - nums[n] in adder:
                return [adder[target - nums[n]], n]
            else:
                adder[nums[n]] = n
        
