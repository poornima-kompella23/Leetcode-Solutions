class Solution(object):
    def countDominantElements(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        if len(nums)==1:
            return 1
        c=0
        for i in range(1,len(nums)-1):
            if (nums[i]*2)>=(nums[i-1]+nums[i+1]):
                c+=1
        if nums[0]>=nums[1]:
            c+=1
        if nums[-1]>=nums[-2]:
            c+=1
        return c