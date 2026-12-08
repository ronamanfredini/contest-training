from typing import List

class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        memo = {}
        if len(nums) <= 1:
            return 1
        def dfs(i):
            if i  + 1 >= len(nums):
                return 1

            if i in memo:
                return memo.get(i)

            count = 1
            for j in range(i + 1, len(nums)):
                if nums[j] > nums[i]:
                    count = max(count, 1 + dfs(j))

            memo[i] = count
            return count

        longest = 0
        for i in range(len(nums)):

            longest = max(longest, dfs(i))


        return longest

def run_case(nums: List[int]) -> None:
    """Run lengthOfLIS on nums and print the result."""
    print(f"nums={nums}")
    print(f"  got={Solution().lengthOfLIS(nums)}")


run_case([9, 1, 4, 2, 3,3, 7])
