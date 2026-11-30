class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        
        start = 0
        end = len(nums)-1
        ans = [0]*len(nums)

        ptr = len(nums)-1
        while start <= end:
            if abs(nums[start]) >= abs(nums[end]):
                ans[ptr] = nums[start]**2
                ptr -= 1
                start += 1
            else:
                ans[ptr] = nums[end]**2
                ptr -= 1
                end -= 1
        
        return ans
