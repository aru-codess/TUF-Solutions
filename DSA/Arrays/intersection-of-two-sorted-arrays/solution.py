class Solution:
    def intersectionArray(self, a, b):
        i, j = 0, 0
        n1, n2 = len(a), len(b)
        intersec = []

        while i < n1 and j < n2:
            if a[i] == b[j]:
                # if len(intersec) == 0 or intersec[-1] != a[i]:
                intersec.append(a[i])
                i += 1
                j += 1
            
            elif a[i] > b[j]: j += 1
            else: i += 1
        return intersec