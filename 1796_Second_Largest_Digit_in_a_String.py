from collections import defaultdict


class Solution:
    def secondHighest(self, s: str) -> int:
        res = defaultdict(bool)
        for c in s:
            if c.isdigit():
                res[c] = True
        return -1 if len(res) < 2 else int(sorted(res.keys())[-2])


if __name__ == "__main__":
    print(Solution().secondHighest("dfa12321afd"))
