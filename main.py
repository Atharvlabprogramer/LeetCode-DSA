class Solution:
    def reverse(self, x: int) -> int:
        if x < 0 :
            x = str(abs(x))
            y = x[::-1]
            x = int(y)
            return x*-1
        else:
            x = str(x)
            y = x[::-1]
            x = int(y)
            return x


c = Solution()
print(c.reverse(1534236469))
