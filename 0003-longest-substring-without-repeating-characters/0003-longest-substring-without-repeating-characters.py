class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        char_dict = {}
        longest_res = 0
        cur_length = 0

        for i in range(len(s)):
            if s[i] not in char_dict:
                cur_length += 1
                char_dict[s[i]] = i
            else:
                longest_res = max(longest_res, cur_length)
                cur_length = min(cur_length+1, i - char_dict[s[i]])
                char_dict[s[i]] = i

        longest_res = max(longest_res, cur_length)

        return longest_res