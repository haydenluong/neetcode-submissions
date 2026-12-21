class Solution:
    def search(self, nums: list[int], target: int) -> int:
        l, r = 0, len(nums) - 1
        while l <= r: 
            m = (l + r) // 2 
            if nums[m] == target: 
                return m
            
            # check which section its in
            elif nums[m] >= nums[l]:
                # if target is larger than mid or if target is smaller than nums[l] then it must be to the right 
                if target > nums[m] or target < nums[l]:
                    l = m + 1 
                else: 
                    r = m - 1 
            else:
                # in right sorted portion, if target is smaller then mid or if target is larger than nums[r] then it must be to left of m 
                if target < nums[m] or target > nums[r]: 
                    r = m - 1 
                else: 
                    l = m + 1 
        return -1 


            