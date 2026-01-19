class Solution:
    def minOperations(self, nums: List[int], k: int) -> int:
        collected = set()
        for i in range(len(nums) - 1, -1, -1):
            if nums[i] <= k:
                collected.add(nums[i])
            if len(collected) == k:
                return len(nums) - i
        return len(nums)