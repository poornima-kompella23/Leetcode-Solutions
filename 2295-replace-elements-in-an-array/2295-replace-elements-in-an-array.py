class Solution(object):
    def arrayChange(self, nums, operations):
        """
        :type nums: List[int]
        :type operations: List[List[int]]
        :rtype: List[int]
        """
        d={}
        for i in range(len(nums)):
            d[nums[i]]=i
        for x in operations:
            i=d[x[0]]
            nums[i]=x[1]
            d[x[1]]=i
        return nums