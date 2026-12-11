class Solution(object):
    def myAtoi(self, s):
        """
        :type s: str
        :rtype: int
        """
        MAX_POS = (1 << 31) - 1   # 2147483647
        MAX_NEG = 1 << 31         # 2147483648

        n = len(s)
        i = 0

        # 1. Skip leading spaces
        while i < n and s[i] == " ":
            i += 1

        # 2. Optional sign
        sign = 1
        if i < n and s[i] in ("+", "-"):
            if s[i] == "-":
                sign = -1
            i += 1

        # 3. Convert digits and clamp to 32-bit signed range
        result = 0
        limit = MAX_POS if sign == 1 else MAX_NEG

        while i < n and "0" <= s[i] <= "9":
            digit = ord(s[i]) - ord("0")
            if result > limit // 10 or (result == limit // 10 and digit > limit % 10):
                return MAX_POS if sign == 1 else -MAX_NEG
            result = result * 10 + digit
            i += 1

        return sign * result