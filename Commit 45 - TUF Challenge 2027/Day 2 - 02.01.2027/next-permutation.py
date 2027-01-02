class Solution:
    def nextPermutation(self, nums):
        # One check from the right to find the inflection point
        pivot = len(nums) - 2
        while pivot >= 0:
            if nums[pivot] < nums[pivot + 1]:
                break
            pivot -= 1
        
        if pivot == -1:
            l, r = 0, len(nums) - 1
            while l <= r:
                nums[l], nums[r] = nums[r], nums[l]
                l += 1
                r -= 1
            return

        greater_index = len(nums) - 1
        greater_element = nums[-1]


        for i in range(len(nums) - 1, pivot, -1):
            if nums[i] > nums[pivot]:
                greater_index = i
                break

        print(f"{pivot}")
        print(f"{greater_index}")
        nums[pivot], nums[greater_index] = nums[greater_index], nums[pivot]
        l, r = pivot + 1, len(nums) - 1
        while l <= r:
            nums[l], nums[r] = nums[r], nums[l]
            l += 1
            r -= 1