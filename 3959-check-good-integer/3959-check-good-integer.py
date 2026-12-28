class Solution(object):
    def checkGoodInteger(self, n):
        """
        :type n: int
        :rtype: bool
        """
        s1=0
        s2=0
        for i in str(n):
            s1+=int(i)
            s2+=int(i)**2
        if s2-s1>=50:
            return True
        return False