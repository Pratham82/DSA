class Solution:
    def search(self, nums, target):
        low = 0
        high = len(nums)

        while low < high:
            mid = (low + high) // 2

            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                low = mid + 1
            else:
                high = mid

        return -1


print(Solution().search([-1, 0, 3, 5, 9, 12], 2))
