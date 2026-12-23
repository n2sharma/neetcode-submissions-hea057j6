class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)

        max_left_building_heights = [0] * n
        max_right_builidng_heights = [0] * n

        max_left_building_heights[0] = height[0]

        for i in range(1, n):
            current_building_height = height[i]
            max_left_building_heights[i] = max(max_left_building_heights[i-1], current_building_height)
        
        max_right_builidng_heights[n-1] = height[n-1]
        for i in range(n-2, -1, -1):
            current_building_height = height[i]
            max_right_builidng_heights[i] = max(max_right_builidng_heights[i+1], current_building_height)
        
        total_water = 0
        for i in range(n):
            current_building_height = height[i]
            max_left_building_height = max_left_building_heights[i]
            max_right_builidng_height = max_right_builidng_heights[i]
            water = min(max_left_building_height, max_right_builidng_height) - current_building_height
            total_water += water
        
        return total_water
