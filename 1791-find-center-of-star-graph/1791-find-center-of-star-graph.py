class Solution(object):
    def findCenter(self, edges):
        """
        :type edges: List[List[int]]
        :rtype: int
        """
        l=[]
        c=0
        for i in edges:
            c+=1
            for j in i:
                l.append(j)
        for i in l:
            if l.count(i)==c:
                return i