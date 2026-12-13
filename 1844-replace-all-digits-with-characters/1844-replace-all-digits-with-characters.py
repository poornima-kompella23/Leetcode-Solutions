class Solution(object):
    def replaceDigits(self, s):
        """
        :type s: str
        :rtype: str
        """
        if len(s)%2==0:
            l=list(s)
        else:
            s1=s[:-1]
            l=list(s1)
        for i in range(0,len(l),2):
            l[i+1]=chr(ord(l[i])+int(l[i+1]))
        s2="".join(l)
        if len(s2)==len(s):
            return s2
        else:
            return s2+s[-1]