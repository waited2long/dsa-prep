# Watch striver's explanation, but that's not great either
# This is definitely one of those questions that need to be memorized
class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        el1, el2, count1, count2 = -inf, -inf, 0, 0
        for num in nums:
            if count1 == 0 and num != el2:
                count1 = 1
                el1 = num
            elif count2 == 0 and num != el1:
                count2 = 1
                el2 = num
            else:
                if num == el1:
                    count1 += 1
                elif num == el2:
                    count2 += 1
                else:
                    count1 -= 1
                    count2 -= 1
        counter = {el1: 0, el2: 0}
        n3 = len(nums) // 3
        for num in nums:
            if num == el1:
                counter[el1] += 1
            elif num == el2:
                counter[el2] += 1
        
        answer = []
        for key, value in counter.items():
            if value > n3:
                answer.append(key)

        return answer