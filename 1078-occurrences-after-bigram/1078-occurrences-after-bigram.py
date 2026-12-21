class Solution(object):
    def findOcurrences(self, text, first, second):
        """
        :type text: str
        :type first: str
        :type second: str
        :rtype: List[str]
        """
        l=[]
        t=text.split()
        for i in range(len(t)-2):
            if t[i]==first and t[i+1]==second:
                l.append(t[i+2])
        return l