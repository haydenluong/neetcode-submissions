class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        maxArea = 0
        stack = []

        for i, h in enumerate(heights): 
            start = i # where it starts, this could change if it extends backwards
            while stack and stack[-1][1] > h: 
                index, height = stack.pop()
                maxArea = max(maxArea, height * (i - index))
                start = index #extends backwards if its smaller 
            stack.append((start, h))

        for i, h in stack: 
            maxArea = max(maxArea, h * (len(heights) - i)) 
        return maxArea