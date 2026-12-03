from collections import deque
from typing import List

class Solution:
    def sortItems(self, n: int, m: int, group: List[int], beforeItems: List[List[int]]) -> List[int]:
        group = group[:]
        for i in range(n):                       # every group-less item becomes its own group
            if group[i] == -1:
                group[i] = m
                m += 1

        def topo(size, adj, indeg):
            q = deque(i for i in range(size) if indeg[i] == 0)
            order = []
            while q:
                u = q.popleft()
                order.append(u)
                for v in adj[u]:
                    indeg[v] -= 1
                    if indeg[v] == 0:
                        q.append(v)
            return order if len(order) == size else []

        iadj = [[] for _ in range(n)]; iin = [0] * n
        gadj = [[] for _ in range(m)]; gin = [0] * m
        for i in range(n):
            for b in beforeItems[i]:
                iadj[b].append(i); iin[i] += 1           # item rule: b before i
                if group[b] != group[i]:
                    gadj[group[b]].append(group[i]); gin[group[i]] += 1   # group rule

        items = topo(n, iadj, iin)
        groups = topo(m, gadj, gin)
        if not items or not groups:                      # n >= 1, so [] means a cycle
            return []

        bucket = [[] for _ in range(m)]
        for it in items:                                 # keeps item order inside each group
            bucket[group[it]].append(it)
        res = []
        for g in groups:
            res.extend(bucket[g])
        return res