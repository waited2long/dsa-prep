from math import inf


class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        maximum_subarray_sum = -inf
        curr_subarray_sum = 0

        for num in nums:
            curr_subarray_sum += num
            maximum_subarray_sum = max(maximum_subarray_sum, curr_subarray_sum)
            if curr_subarray_sum < 0:
                curr_subarray_sum = 0

        return maximum_subarray_sum