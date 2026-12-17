class Solution {
    public int divide(int dividend, int divisor) {
        // Overflow case: -2^31 / -1 = 2^31, which exceeds 32-bit signed int max (2^31 - 1)
        if (dividend == Integer.MIN_VALUE && divisor == -1) {
            return Integer.MAX_VALUE;
        }

        // Determine whether the quotient should be negative
        boolean negative = (dividend < 0) ^ (divisor < 0);

        // Use long so Math.abs(Integer.MIN_VALUE) does not overflow
        long dvd = Math.abs((long) dividend);
        long dvs = Math.abs((long) divisor);
        long quotient = 0;

        while (dvd >= dvs) {
            long temp = dvs;
            long multiple = 1;

            // Shift divisor left while doubling stays within remaining dividend
            while ((temp << 1) <= dvd) {
                temp <<= 1;
                multiple <<= 1;
            }

            dvd -= temp;
            quotient += multiple;
        }

        long result = negative ? -quotient : quotient;
        return (int) result;
    }
}