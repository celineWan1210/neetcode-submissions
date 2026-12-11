class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        i = 0
        ans = [0] * len(nums) * 2
        for _ in ans:
            if  i - len(nums) >= 0:
                ans[i] = nums[i - len(nums)]
            else:
                ans[i] = nums[i]
            i += 1
        return ans