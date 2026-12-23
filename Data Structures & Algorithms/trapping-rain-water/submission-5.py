class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)

        prefix_max = [0] * n
        suffix_max = [0] * n

        prefix_max[0] = height[0] #initilize the first element
        for i in range(1, n):
            prefix_max[i] = max(prefix_max[i-1], height[i])

        suffix_max[n-1] = height[n-1] #initilize the last element
        for i in range(n-2, -1, -1):
            suffix_max[i] = max(suffix_max[i+1], height[i])
        
        total_water = 0

        for i in range(n):
            water = min(prefix_max[i], suffix_max[i]) - height[i]
            total_water += max(0, water)
        
        return total_water

        