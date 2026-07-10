class Solution:
    def longestPalindrome(self, s):
        if len(s) < 2:
            return s

        start = 0
        maxLen = 1

        def expand(left, right):
            while left >= 0 and right < len(s) and s[left] == s[right]:
                left -= 1
                right += 1
            return left + 1, right - left - 1

        for i in range(len(s)):
            left1, len1 = expand(i, i)
            left2, len2 = expand(i, i + 1)

            if len1 > maxLen:
                start = left1
                maxLen = len1

            if len2 > maxLen:
                start = left2
                maxLen = len2

        return s[start:start + maxLen]