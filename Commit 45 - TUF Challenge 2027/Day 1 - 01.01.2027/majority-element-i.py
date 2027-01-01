class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        # One pass over the array using Boyer-Moore voting
        n_by_2_floor = len(nums) // 2
        majority_element = nums[0]
        count = 1

        for i in range(1, len(nums)):
            if nums[i] == majority_element:
                count += 1
            else:
                if count == 0:
                    count = 1
                    majority_element = nums[i]
                else:
                    count -= 1

        return majority_element