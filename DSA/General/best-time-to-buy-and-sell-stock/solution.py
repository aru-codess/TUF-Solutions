class Solution:
    def stockBuySell(self, arr, n):
        max_prof = -1e9
        min_till = 0

        i = 1

        while i < n:
            if arr[i] < arr[min_till]:
                min_till = i
            max_prof = max(max_prof, arr[i] - arr[min_till])
            i += 1
        
        return 0 if max_prof == -1e9 else max_prof 