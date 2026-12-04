
class Solution:
  def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i in range(len(nums)):
            for n in range(len(nums)):
                if n + 1 < len(nums):
                    if nums[i] + nums[n + 1] == target:
                        if n + 1 != i:
                            return [i, n + 1]
        return []


#daily question

class DailySolution:
    # Approach: Linear Symmetric Scan (Accepted - 673/673 testcases, 2 ms)
    # Time Complexity: O(n) | Space Complexity: O(1)
    def firstMatchingIndex(self, s: str) -> int:
        n = len(s)
        for i in range(n):
            if s[i] == s[n - i - 1]:
                return i
        return -1
