class Solution(object):
    def hasSpecialSubstring(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: bool
        """
        l=[]
        c=0
        for i in range(len(s)-1):
            if s[i]==s[i+1]:
                c+=1
            else:
                c+=1
                l.append(c)
                c=0
        l.append(c+1)
        for i in l:
            if i==k:
                return True
        return False