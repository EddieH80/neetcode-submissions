class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        s_counts = {}
        t_counts = {}
        for i in range(len(s)):
            if (s[i] not in s_counts):
                s_counts[s[i]] =  1
            else:
                s_counts[s[i]] += 1
            if (t[i] not in t_counts):
                t_counts[t[i]] =  1
            else:
                t_counts[t[i]] += 1
        for key, value in s_counts.items():
            if key not in t_counts or t_counts[key] != value:
                return False
        return True