class Solution:
    def findMin(self, nums: List[int]) -> int:
        n = len(nums)
        midpoint = int(n/2)
        left = 0
        right = n-1



        while left < right:
            midpoint = left + (right - left) // 2
            if nums[midpoint] < nums[right]:
                #min is on the right side
                right = midpoint
            else: #min is on left side
                left = midpoint + 1
                
        return nums[left]
