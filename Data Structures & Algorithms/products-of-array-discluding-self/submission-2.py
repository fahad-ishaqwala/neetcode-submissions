class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prd, cnt_zero = 1, 0
        for n in nums:
            if n == 0:
                cnt_zero += 1
            else:
                prd *= n

        result = [0] * len(nums)

        for i in range(len(nums)):
            if cnt_zero > 1:
                result[i] = 0
            elif cnt_zero == 1:
                if nums[i] == 0:
                    result[i] = prd
                else:
                    result[i] = 0
            else:
                result[i] = prd // nums[i]

        return result

        