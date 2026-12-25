class Solution:
    def searchInsert(self, nums, target):
        low =  0
        high = len(nums)

        while low < high:
            mid =  (low + high) //2
            if nums[mid] < target:
                low = mid +1
            else:
                high = mid
        return low


print(Solution().searchInsert([1, 3, 5, 6], 5))
print(Solution().searchInsert([1, 3, 5, 6], 7))
