class Solution(object):
    def fib(self, n):
        """
        :type n: int
        :rtype: int
        """
        l=[0,1]
        for i in range(2,n+1):
            c=l[i-1]+l[i-2]
            l.append(c)
        return l[n]