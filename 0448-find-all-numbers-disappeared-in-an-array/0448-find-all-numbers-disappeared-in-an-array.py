class Solution(object):
    def findDisappearedNumbers(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        n=len(nums)
        l=[]
        for i in range(1,n+1):
            l.append(i)
        set_a=set(l)
        set_b=set(nums)
        r=list(set_a-set_b)
        return sorted(r)