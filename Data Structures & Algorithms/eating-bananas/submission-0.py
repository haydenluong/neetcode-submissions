class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        l, r = 1, max(piles)
        k = max(piles)
        while l <= r: 
            m =  (l + r) // 2
            hours = sum(math.ceil(p / m) for p in piles)
            if hours > h:  #the number is too small 
                l = m + 1  
            else:          #m works so try smaller 
                r = m - 1
                k = min(k, m) 
        return k 