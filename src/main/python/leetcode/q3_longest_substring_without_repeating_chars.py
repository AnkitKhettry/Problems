"""
Given a string s, find the length of the longest
substring
 without repeating characters.

Example:

Input: s = "abcbacbb"
Output: 3
Explanation: The answer is "abc", with the length of 3.
"""

def length_of_longest_substring(s):
    i = 0
    set_of_chars = set([s[0]])
    max_length = 1

    for j in range(1, len(s)):
        if s[j] in set_of_chars:
            while s[i] != s[j]:
                set_of_chars.remove(s[i])
                i = i + 1
            i = i + 1
        else:
            set_of_chars.add(s[j])
        max_length = max(max_length, j - i + 1)

    return max_length


if __name__ == "__main__":
    assert length_of_longest_substring("abcbcdeb")==4
    assert length_of_longest_substring("abcabcbb") == 3
    assert length_of_longest_substring("pwwkew") == 3
