1. Two Sum
Problem Statement:
You are given an array of integers nums and an integer target, return indices of the two numbers such that they add up to target.
You may assume that each input would have exactly one solution, and you may not use the same element twice.
You can return the answer in any order.

Example 1:
Input: nums = [2,7,11,15], target = 9
Output: [0,1]
Explanation:
The sum of nums[0] and nums[1] is 2 + 7 = 9, which equals the target. Therefore, the indices [0, 1] are returned.
Example 2:
Input: nums = [3,2,4], target = 6
Output: [1,2]
Explanation:
The sum of nums[1] and nums[2] is 2 + 4 = 6, which equals the target. Therefore, the indices [1, 2] are returned.
Example 3:
Input: nums = [3,3], target = 6
Output: [0,1]
Explanation:
The sum of nums[0] and nums[1] is 3 + 3 = 6, which equals the target. Therefore, the indices [0, 1] are returned.

My Learning and technique: 
Leet Code Day 02:

Today the task was easy but full of nested if conditions and nested loops.The task was that suppose there is an array of number like nums = [1,2,9] and target is 10 so your output print[0,2]. I encounter several runtime errors and and mostly because of the some use case remaiNs unsolved during execution through my logic.There were 66 total use cases(means your code run against 66 different input to check its validity) and in first attempt 16/66 use cases were solved then i change my logic it got decrement to 3/66 and then again shift of logic increase it upto 48/66 and then 61/66 and then eventually 66/66(All use cases get solved). Today the problem was easy but the technique inside was a little bit tricky but after attempting alot of logic shifts it actually works.
What I have learn: I have learn the running of the loops and if else condition(in python) and further more a little bit pattern recognizing in problem.

BTW I also solve the daily question of the leetcode and it was very easy the pattern or the condition was already given inside the description of the problem so i just have to code the syntax of the if else loop and then put the pattern inside it.It takes only 10 minutes but the leet code problem takes 4x more time than it.

My technique in todays problem solving: READ THE DESCRITPION ---> ANALYZE IMPORTANT POINTS -----> Learn the syntax of the if else(through w3 schools)-----> TRY TO CODE -----> FAILED( : | ) -----> REBUILT LOGIC(4 Times) + DRY RUN -----> SUBMIT (SUCCEDDED
Code:
class Solution(object):
    def twoSum(self, nums, target):
        for i in range(len(nums)):
            for n in range(len(nums)):
                  if n+1 < len(nums):
                      if nums[i] + nums[n+1]== target:
                            if n+1 != i:
                              return i,n+1

 
 
Daily Question:
3884. First Matching Character From Both Ends
You are given a string s of length n consisting of lowercase English letters.
Return the smallest index i such that s[i] == s[n - i - 1].
If no such index exists, return -1.
 
Example 1:
Input: s = "abcacbd"
Output: 1
Explanation:
At index i = 1, s[1] and s[5] are both 'b'.
No smaller index satisfies the condition, so the answer is 1.
Example 2:
Input: s = "abc"
Output: 1
Explanation:
At index i = 1, the two compared positions coincide, so both characters are 'b'.
No smaller index satisfies the condition, so the answer is 1.
Example 3:
Input: s = "abcdab"
Output: -1
Explanation:
For every index i, the characters at positions i and n - i - 1 are different.
Therefore, no valid index exists, so the answer is -1.
 
Constraints:
•	1 <= n == s.length <= 100
•	s consists of lowercase English letters.
class Solution(object):
    def firstMatchingIndex(self, s):
  
        n = len(s)
        for i in range(n):
            if s[i] == s[n - i - 1]:
                 return i
        return -1
sol = Solution()
sol.firstMatchingIndex('abcacbd')     
 

  
