class Solution(object):
    def generateKey(self, num1, num2, num3):
        """
        :type num1: int
        :type num2: int
        :type num3: int
        :rtype: int
        """
        s1=""
        s2=""
        s3=""
        for i in range(4-len(str(num1))):
            s1+="0"
        s1=s1+str(num1)
        for i in range(4-len(str(num2))):
            s2+="0"
        s2=s2+str(num2)
        for i in range(4-len(str(num3))):
            s3+="0"
        s3=s3+str(num3)
        s4=""
        s4+=str(min(int(s1[0]),int(s2[0]),int(s3[0])))
        s4+=str(min(int(s1[1]),int(s2[1]),int(s3[1])))
        s4+=str(min(int(s1[2]),int(s2[2]),int(s3[2])))
        s4+=str(min(int(s1[3]),int(s2[3]),int(s3[3])))
        return int(s4)