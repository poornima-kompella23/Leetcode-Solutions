class Solution(object):
    def secondHighest(self, s):
        """
        :type s: str
        :rtype: int
        """
        l=[]
        for i in s:
            if i.isdigit():
                l.append(i)
        l1=list(set(l))
        l=sorted(l1)
        if len(list(set(l)))<=1:
            return -1
        else:
            return int(l[-2])