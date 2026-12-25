class Solution(object):
    def kthCharacter(self, k):
        """
        :type k: int
        :rtype: str
        """
        word="a"
        for i in range(k):
            s=word
            s1=""
            for j in s:
                c=ord(j)
                s1+=chr(c+1)
            word+=s1
            if len(word)>=k:
                return word[k-1]