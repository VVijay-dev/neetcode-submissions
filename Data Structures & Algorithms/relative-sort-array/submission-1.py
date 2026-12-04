class Solution:
    def relativeSortArray(self, arr1: List[int], arr2: List[int]) -> List[int]:
        result = []

        for i in range(len(arr2)):
            for j in range(len(arr1)):
                if arr2[i] == arr1[j]:
                    result.append(arr1[j])
        remaining = []
        for num in arr1:
            if num not in arr2:
                remaining.append(num)

        remaining.sort()

        result.extend(remaining)
        return result