Leet Code Day 1:
Problem Statement:
My learning:
Basically in this problem I solve the problem of the reversing the String.My solution was very simple and to the point and accepted at first attempt. But the RESPONSE TIME was 218 ms which is not good  so I have analyze the code that have the better response time and learn some new concepts from it.These are:
 
those solutions we have 0ms of the reponse time they dont print out the reverse string they just put in the concept of the reverse function and return the array that's it and the other solution I have see is that they use the variable to store the index of the array and then they run the while loop on the code to print out the array in the reverse manner and so in conclusion m my whole logic was true but the printing the array of string make the response time of my code more longer and the concepts that I fresh are reversal of string passing the value to the method  using the object of the class.                                        
 my whole technique that i use : GO TO PROBLEM --> UNDERSTAND THE PROBLEM --->  PIN IMPORTANT TOPICS INSIDE PROBLEM ------> REFRESH THE CONCEPTS OF THE PYTHON FUNCTIONS AND VALUE PASSING TO THE METHODS(I learn them from the google python course + w3 schools) -------> COME BACK TO PROBLEM ------> THEN SOLVE IT -------> SUBMIT : -)   

 <img width="1600" height="844" alt="image01" src="https://github.com/user-attachments/assets/91be5d16-5f4c-4fff-88fd-ce4fb1b03e71" />
<img width="1159" height="895" alt="image02" src="https://github.com/user-attachments/assets/a48ad8f8-ab1e-439f-9e20-8aed5cedee98" />


 
My Code:
class Solution(object):
    def reverseString(self, s):
        s.reverse()
        for s in s:
            print(s)
sol = Solution()
sol.reverseString(["H","a","n","n","a","h"])
 

