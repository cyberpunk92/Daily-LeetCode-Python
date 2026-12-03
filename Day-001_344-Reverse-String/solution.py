class Solution(object):
    def reverseString(self, s):
        s.reverse()
        for s in s:
            print(s)
sol = Solution()
sol.reverseString(["H","a","n","n","a","h"])
