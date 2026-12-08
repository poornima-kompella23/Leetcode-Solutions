class Solution(object):
    def stringHash(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: str
        """
        l=[]
        for i in range(0,len(s),k):
            s1=s[i:i+k]
            n=0
            for j in s1:
                n+=(ord(j)-97)
            l.append(n%26)
        s2=""
        for i in l:
            s2+=chr(i+97)
        return s2