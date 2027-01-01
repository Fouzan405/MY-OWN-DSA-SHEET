'''Two Sum
You are given an array of integers nums and an integer target, 
return indices of the two numbers such that they add up to target.

You may assume that each input would have exactly one solution, 
and you may not use the same element twice.

You can return the answer in any order.

Example 1:
Input: nums = [2,7,11,15], target = 9
Output: [0,1]

Explanation:
The sum of nums[0] and nums[1] is 2 + 7 = 9, which equals the target.
Therefore, the indices [0, 1] are returned.

Example 2:
Input: nums = [3,2,4], target = 6
Output: [1,2]

Explanation:
The sum of nums[1] and nums[2] is 2 + 4 = 6, which equals the target. Therefore, the indices [1, 2] are returned.

Example 3:
Input: nums = [3,3], target = 6
Output: [0,1]

Explanation:
The sum of nums[0] and nums[1] is 3 + 3 = 6, which equals the target. 
Therefore, the indices [0, 1] are returned.

Constraints:
2 <= nums.length <= 104
-109 <= nums[i] <= 109
-109 <= target <= 109
Only one valid answer exists. '''

# BRUTE FORCE
'''def two_sum(arr, target):
   for i in range(len(arr)):
       for j in range(i +1, len(arr)):
           if arr[i] + arr[j] == target:
               return [i, j]
   return False
print(two_sum([2,7,11,15], 17))

time - o(n^2)
space - o(1)'''

#OPTIMIZED USING HASH MAP
def two_sum(arr, target):
    compliments = {}
    for i, num in enumerate(arr):
        compliment = target - num
        if compliment in compliments:
            return [compliments[compliment], i]
        else:
            compliments[num] = i
    return False
print(two_sum([2,7,11,15], 17))

# time - o(n)
# space - o(N)
            


