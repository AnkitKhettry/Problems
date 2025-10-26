"""
Given a string s and a dictionary of strings wordDict, return true if s can be segmented into a space-separated sequence of one or more dictionary words.
Note that the same word in the dictionary may be reused multiple times in the segmentation.

Example 1:
Input: s = "leetcode", wordDict = ["leet","code"]
Output: true
Explanation: Return true because "leetcode" can be segmented as "leet code".

Example 2:
Input: s = "catsandog", wordDict = ["cats","dog","sand","and","cat"]
Output: false
"""

def word_break(s, wordDict):
    str_len = len(s)
    flags = [False] * str_len

    for i in range(0, str_len):
        if i == 0 or flags[i - 1] is True:
            for word in wordDict:
                if len(word) <= str_len - i and word == s[i: i + len(word)]:
                    flags[i - 1 + len(word)] = True

    return flags[str_len - 1]


if __name__ == "__main__":
    assert word_break("applepenapple", ["apple", "pen"])
    assert not word_break("catsandog", ["cats", "dog", "sand", "and", "cat"])
