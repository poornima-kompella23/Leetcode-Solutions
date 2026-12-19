class Solution(object):
    def isPrefixString(self, s, words):
        """
        :type s: str
        :type words: List[str]
        :rtype: bool
        """
        s1=""
        for i in words:
            s1+=i
            if len(s1)==len(s):
                break
        if s1==s:
            return True
        return False