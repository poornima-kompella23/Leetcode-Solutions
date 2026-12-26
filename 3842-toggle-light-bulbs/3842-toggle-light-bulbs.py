class Solution(object):
    def toggleLightBulbs(self, bulbs):
        """
        :type bulbs: List[int]
        :rtype: List[int]
        """
        l=[]
        for i in set(bulbs):
            if bulbs.count(i)%2==1:
                l.append(i)
        return sorted(l)