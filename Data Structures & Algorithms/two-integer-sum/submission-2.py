class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i , val in enumerate(nums):
            num2 = target - val
            if num2 in seen:
                return [seen[num2], i]
            seen[val]= i 
            
