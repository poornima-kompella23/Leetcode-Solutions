class Solution(object):
    def convertToBase7(self, num):
        """
        :type num: int
        :rtype: str
        """
        if num==0:
            return "0"
        num1=abs(num)
        s=""
        while num1>0:
            r=num1%7
            s=str(r)+s
            num1=num1//7
        if num>0:
            return s
        else:
            return "-"+s
