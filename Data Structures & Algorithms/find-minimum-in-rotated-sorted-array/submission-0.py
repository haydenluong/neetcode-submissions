class Solution:
    def findMin(self, nums: List[int]) -> int:
        res = max(nums)

        l, r = 0, len(nums) - 1 
        while l <= r: 
            m = (l + r) // 2
            if nums[m] > nums[r]:
                l = m + 1 
            elif nums[m] < nums[r]: 
                res = min(res, nums[m])
                r = m - 1 
            else: 
                res = min(res, nums[m])
                break
        return res 
