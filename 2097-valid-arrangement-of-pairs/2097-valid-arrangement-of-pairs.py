from collections import defaultdict
from typing import List

class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:
        adj = defaultdict(list)
        diff = defaultdict(int)                 # out-degree minus in-degree
        for a, b in pairs:
            adj[a].append(b)
            diff[a] += 1
            diff[b] -= 1
        start = pairs[0][0]
        for node, d in diff.items():
            if d == 1:                          # an Euler path must start where out = in + 1
                start = node
                break
        stack, path = [start], []               # iterative Hierholzer
        while stack:
            u = stack[-1]
            if adj[u]:
                stack.append(adj[u].pop())
            else:
                path.append(stack.pop())
        path.reverse()
        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]