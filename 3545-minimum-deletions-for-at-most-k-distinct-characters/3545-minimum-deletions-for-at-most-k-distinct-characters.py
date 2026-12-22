class Solution(object):
    def minDeletion(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        l=[]
        for i in set(s):
            c=s.count(i)
            l.append(c)
        l=sorted(l)[::-1]
        l=l[k:]
        if l!=[]:
            return sum(l)
        return 0