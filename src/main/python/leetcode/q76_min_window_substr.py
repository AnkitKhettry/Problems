"""
Given two strings s and t of lengths m and n respectively, return the minimum window substring of s such that every character in t (including duplicates) is included in the window. If there is no such substring, return the empty string "".

The testcases will be generated such that the answer is unique.



Example 1:

Input: s = "ADOBECODEBANC", t = "ABC"
Output: "BANC"
Explanation: The minimum window substring "BANC" includes 'A', 'B', and 'C' from string t.
Example 2:

Input: s = "a", t = "a"
Output: "a"
Explanation: The entire string s is the minimum window.
Example 3:

Input: s = "a", t = "aa"
Output: ""
Explanation: Both 'a's from t must be included in the window.
Since the largest window of s only has one 'a', return empty string.
"""

#I am looking to solve the minimum window substring problem on leetcode. Below is my code. Can you help me optimioze it?

class Solution(object):
    def minWindow(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: str
        """

        if len(t) > len(s):
            return ""

        map_t = {}
        for ch in t:
            map_t[ch] = map_t.get(ch, 0) + 1

        def is_subset_of(mapt, maps):
            for ch in mapt:
                if maps.get(ch, 0) < mapt[ch]:
                    return False
            return True

        min_substr = None
        left = 0
        right = len(t) - 1
        map_s = {}
        for ch in s[left: right]:
            map_s[ch] = map_s.get(ch, 0) + 1

        while right < len(s):
            map_s[s[right]] = map_s.get(s[right], 0) + 1
            while is_subset_of(map_t, map_s):
                if not min_substr or len(min_substr) > right - left + 1:
                    min_substr = s[left: right + 1]
                map_s[s[left]] = map_s[s[left]] - 1
                left += 1
            right += 1

        if not min_substr:
            return ""
        return min_substr


if __name__ == "__main__":
    assert (Solution().minWindow("ADOBECODEBANC", "ABC") == "BANC")
    assert (Solution().minWindow("a", "aa") == "")
    assert (Solution().minWindow("a", "a") == "a")
