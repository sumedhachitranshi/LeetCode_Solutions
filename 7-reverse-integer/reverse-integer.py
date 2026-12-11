class Solution(object):
    def reverse(self, x):
        """
        :type x: int
        :rtype: int
        """
        MAX_POS = (1 << 31) - 1   # 2147483647
        MAX_NEG = 1 << 31         # 2147483648 (magnitude of -2^31)

        sign = -1 if x < 0 else 1
        n = abs(x)
        rev = 0
        limit = MAX_POS if sign == 1 else MAX_NEG

        while n != 0:
            digit = n % 10
            n //= 10

            # Check overflow before rev * 10 + digit
            if rev > limit // 10 or (rev == limit // 10 and digit > limit % 10):
                return 0

            rev = rev * 10 + digit

        return sign * rev