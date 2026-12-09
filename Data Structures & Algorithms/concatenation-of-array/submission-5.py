class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        return nums + nums
        # length = len(nums)
        # print (f'length = {length}')
        # ans = [0] * (2*length)
        # for i in range(length):
        #     ans[i]=nums[i]
        #     j = i + length
        #     print(f'j = {j}')
        #     ans[j] = nums[i]
        # return ans