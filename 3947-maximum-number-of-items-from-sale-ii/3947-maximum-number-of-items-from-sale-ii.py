from typing import List


class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)
        cnt = [0] * (n + 1)
        for f, p in items:
            cnt[f] += 1
        mult = [0] * (n + 1)
        for f in range(1, n + 1):
            for k in range(f, n + 1, f):
                mult[f] += cnt[k]
        m = min(p for _, p in items)
        groups = []
        for f, p in items:
            d = mult[f] - 1
            if d > 0:
                groups.append((p, d))
        groups.sort()
        rem = budget
        total = 0
        for p, d in groups:
            if p >= 2 * m:
                break
            x = min(d, rem // p)
            total += 2 * x
            rem -= x * p
            if x < d:
                break
        return total + rem // m