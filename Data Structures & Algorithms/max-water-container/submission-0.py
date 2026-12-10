class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r = 0, len(heights) - 1
        sq = 0
        max_sq = 0
        while l < r:
            sq = (r - l) * min(heights[l], heights[r])
            max_sq = max(sq, max_sq)
            if heights[l] > heights[r]:
                r -= 1
            else:
                l += 1
        
        return max_sq