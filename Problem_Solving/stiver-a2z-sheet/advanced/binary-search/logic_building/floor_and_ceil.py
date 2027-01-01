import math


class Solution:
    # Burte force
    # def getFloorAndCeil(self, nums, x):
    #     floor = -1
    #     ceil = math.inf
    #     for i in nums:
    #         if i <= x and i > floor:
    #             floor = i
    #         if i >= x and i < ceil:
    #             ceil = i
    #     return floor, (-1 if ceil == math.inf else ceil)
    #

    def getFloorAndCeil(self, nums, x):
        low, high = 0, len(nums) - 1

        floor = -1
        while low <= high:
            mid = (low + high) // 2
            if nums[mid] <= x:
                floor = nums[mid]
                low = mid + 1
            else:
                high = mid - 1

        low, high = 0, len(nums) - 1
        ceil = -1

        while low <= high:
            mid = (low + high) // 2
            if nums[mid] >= x:
                ceil = nums[mid]
                high = mid - 1
            else:
                low = mid + 1

        return floor, ceil


print(Solution().getFloorAndCeil([3, 4, 4, 7, 8, 10], 5))
