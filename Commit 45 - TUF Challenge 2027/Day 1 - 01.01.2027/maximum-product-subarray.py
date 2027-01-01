# Solve it kadane style
class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        max_left, prod_left, max_right, prod_right = -inf, 1, -inf, 1
        l, r = 0, len(nums) - 1

        for _ in range(len(nums)):
            prod_left *= nums[l]
            prod_right *= nums[r]
            max_left = max(max_left, prod_left)
            max_right = max(max_right, prod_right)
            if prod_left == 0:
                prod_left = 1
            if prod_right == 0:
                prod_right = 1
            l += 1
            r -= 1

        return max(max_left, max_right)