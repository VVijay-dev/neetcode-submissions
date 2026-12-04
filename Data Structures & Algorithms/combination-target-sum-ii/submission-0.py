class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()

        res = []

        def backtrack(index,target,stack):
            if target < 0 :
                return 
            if target == 0:
                res.append(stack.copy())
                return 
            prev = -1
            for i in range(index,len(candidates)):
                if prev == candidates[i]:
                    continue
                stack.append(candidates[i])
                prev = candidates[i]
                backtrack(i+1,target-candidates[i],stack)
                stack.pop()
        backtrack(0,target,[])
        return res
                
        