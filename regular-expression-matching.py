from typing import Optional

class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        memo = {}

        def solve(s_idx, p_idx):
            if (s_idx, p_idx) in memo:
                return memo[(s_idx, p_idx)]
            
            if p_idx == len(p):
                return s_idx == len(s)
            
            first_match = (s_idx < len(s) and
                           (p[p_idx] == s[s_idx] or p[p_idx] == "."))
            
            if p_idx + 1 < len(p) and p[p_idx + 1] == "*":
                res = solve(s_idx, p_idx + 2) or \
                    (first_match and solve(s_idx + 1, p_idx))
            else:
                res = first_match and solve(s_idx + 1, p_idx)
            
            memo[(s_idx, p_idx)] = res
            return res

        return solve(0, 0)


solution = Solution()
print(solution.isMatch("aa", ".*"))
