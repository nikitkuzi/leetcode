from math import ceil


class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)
        for i, v in enumerate(lights):
            if v:
                diff[max(0, i - v)] += 1
                diff[min(n, i + v + 1)] -= 1
        zeros = 0 if diff[0] else 1
        res = 0
        for i in range(1, n):
            diff[i] += diff[i - 1]
            if diff[i] == 0:
                zeros += 1
            else:
                if zeros > 0:
                    res += ceil(zeros / 3)
                    zeros = 0
        if zeros > 0:
            res += ceil(zeros / 3)
            zeros = 0
        return res
