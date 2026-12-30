class Solution(object):
    def kthDistinct(self, arr, k):
        """
        :type arr: List[str]
        :type k: int
        :rtype: str
        """
        c=0
        for i in range(len(arr)):
            if arr.count(arr[i])==1:
                c+=1
            if c==k:
                return arr[i]
        return ""