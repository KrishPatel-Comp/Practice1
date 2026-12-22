
class Solution:
    def divisibleByDigits(self, s):
        count = 0
        digits = set(s)

        for d in range(1, 10):
            if str(d) in digits:
                remainder = 0

                for ch in s:
                    remainder = (remainder * 10 + int(ch)) % d

                if remainder == 0:
                    count += s.count(str(d))

        return count
