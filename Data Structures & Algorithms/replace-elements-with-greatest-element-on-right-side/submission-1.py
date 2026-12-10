class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        # start from last elem
        i = len(arr) - 1
        # space = O(n)
        final = [0] * len(arr)
        while i > 0:
            i -= 1
            final[i] = max(arr[i+1], final[i+1])
        final[len(arr) - 1] = -1
        return final