class Solution(object):
    def maxSubArray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        max_e=-float('inf')
        sum=0
        for i in range(len(nums)):
            sum+=nums[i]
            max_e=max(sum,max_e)
            if sum<0:
                sum=0
            
        return max_e
