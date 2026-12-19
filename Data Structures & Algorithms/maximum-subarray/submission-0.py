class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        ll = rr = 0
        sum = 0
        max_sum = -float("infinity")
        while rr < len(nums):
            sum += nums[rr]
            if sum > max_sum:
                max_sum = sum

            if sum < 0:
                ll = rr + 1
                sum = 0
            rr += 1
        return max_sum
