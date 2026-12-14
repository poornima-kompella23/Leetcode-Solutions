class Solution(object):
    def findMirrorException(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        for i in range(len(nums)):
            s=str(nums[i])
            s1=int(s[::-1])
            if s1 in nums:
                pass
            else:
                return nums[i]
        return -1