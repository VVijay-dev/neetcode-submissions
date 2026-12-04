class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:

        res = []
        negative_ele = []
        pos_ele = []
        for i in nums:
            if i < 0:
                negative_ele.append(i*i)
            else:
                pos_ele.append(i*i)
        i = 0
        j = len(negative_ele)-1
        while i < len(pos_ele) and j >= 0:
            if pos_ele[i] < negative_ele[j]:
                res.append(pos_ele[i])
                i+=1
            else:
                res.append(negative_ele[j])
                j-=1
        while j >= 0:
            res.append(negative_ele[j])
            j-=1
        while i < len(pos_ele):
            res.append(pos_ele[i])
            i+=1
        return res



            




        