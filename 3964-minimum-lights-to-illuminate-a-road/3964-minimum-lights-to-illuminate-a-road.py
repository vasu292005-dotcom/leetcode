class Solution(object):
    def minLights(self, lights):
        """
        :type lights: List[int]
        :rtype: int
        """
        n = len(lights)
        diff = [0] * (n + 1)

        for i, v in enumerate(lights):
            if v > 0:
                diff[max(0, i - v)] += 1
                diff[min(n - 1, i + v) + 1] -= 1

        covered = 0
        dark = 0
        bulbs = 0

        for i in range(n):
            covered += diff[i]
            if covered == 0:
                dark += 1
            else:
                bulbs += (dark + 2) // 3
                dark = 0

        bulbs += (dark + 2) // 3

        return bulbs