class Solution:
    def sortZeroOneTwo(self, nums):
        low, mid, high = 0, 0, len(nums) - 1
        while mid <= high:
            if nums[mid] == 0:
                # Swap with low
                nums[low], nums[mid] = nums[mid], nums[low]
                low += 1
                mid += 1
            elif nums[mid] == 1:
                mid += 1
            elif nums[mid] == 2:
                # Swap with high
                nums[high], nums[mid] = nums[mid], nums[high]
                high -= 1
