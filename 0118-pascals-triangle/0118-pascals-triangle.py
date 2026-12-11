class Solution(object):
    def generate(self, numRows):
        """
        :type numRows: int
        :rtype: List[List[int]]
        """
        result=[]
        for i in range(1,numRows+1):
            temp=[1]
            ans=temp[0]
            for j in range(1,i):
                ans=ans*(i-j)
                ans=ans//j
                temp.append(ans)
            result.append(temp)
        return result
            


        