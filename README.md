# Running Sum of 1D Array

**Platform:** LeetCode  
**Language:** Python 3  
**Difficulty:** Easy  
**Topic:** Array, Prefix Sum

## Problem Description

Given an array `nums`, return the running sum of the array.

The running sum at each index is calculated by adding all elements from the first element up to the current index.

## Example 1

**Input:**
```python
nums = [1, 2, 3, 4]
```

**Output:**
```python
[1, 3, 6, 10]
```

**Explanation:**

- 1 = 1
- 1 + 2 = 3
- 1 + 2 + 3 = 6
- 1 + 2 + 3 + 4 = 10

## Python 3 Solution

```python
from typing import List

class Solution:
    def runningSum(self, nums: List[int]) -> List[int]:
        result = []
        total = 0

        for i in range(len(nums)):
            total = total + nums[i]
            result.append(total)

        return result
```

## Approach

1. Create an empty list called `result`.
2. Initialize `total = 0`.
3. Iterate through the array using a `for` loop.
4. Add the current element to the previous total.
5. Append the updated total to the result list.
6. Return the result list.

## Complexity Analysis

- **Time Complexity:** O(n) – We traverse the array once.
- **Space Complexity:** O(n) – We create a result list to store the running sums.

## Key Concepts Learned

- Python Lists
- For Loop
- `range()` and `len()`
- List `append()` method
- Running Sum / Prefix Sum
- Time and Space Complexity

## Learning Outcome

Learned how to calculate the cumulative sum of array elements using Python 3 and understand the basic concept of Prefix Sum.

---

**Practice Platform:** [LeetCode – Running Sum of 1D Array](https://leetcode.com/problems/running-sum-of-1d-array/)

**Status:** Solved ✅
