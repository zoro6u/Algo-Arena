from functools import lru_cache

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)

        @lru_cache(None)
        def go(i, j, diff):
            # diff = (characters s1 has produced) - (characters s2 has produced), still unmatched wildcards
            if i == n1 and j == n2:
                return diff == 0
            if i < n1 and s1[i].isdigit():            # s1 digits: read 1..3 of them as one length
                val = 0
                for k in range(i, min(i + 3, n1)):
                    if not s1[k].isdigit():
                        break
                    val = val * 10 + int(s1[k])
                    if go(k + 1, j, diff + val):
                        return True
                return False
            if j < n2 and s2[j].isdigit():            # s2 digits: same, but it pays the difference down
                val = 0
                for k in range(j, min(j + 3, n2)):
                    if not s2[k].isdigit():
                        break
                    val = val * 10 + int(s2[k])
                    if go(i, k + 1, diff - val):
                        return True
                return False
            if diff > 0:                              # s1 is ahead, so s2 must spend a letter on a wildcard
                return j < n2 and go(i, j + 1, diff - 1)
            if diff < 0:                              # s2 is ahead, so s1 spends a letter
                return i < n1 and go(i + 1, j, diff + 1)
            # diff == 0: two real letters must match
            return i < n1 and j < n2 and s1[i] == s2[j] and go(i + 1, j + 1, 0)

        return go(0, 0, 0)