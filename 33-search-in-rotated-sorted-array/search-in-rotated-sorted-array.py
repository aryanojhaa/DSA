class Solution:
    def search(self, nums: list[int], target: int) -> int:
        i, j = 0, len(nums)-1

        while i <= j:
            m = i + (j-i)//2
            
            if nums[m] == target:
                return m

            if nums[0] <= nums[m] and target < nums[0]:
                i  = m + 1
                continue
            elif nums[m] <= nums[-1] and nums[-1] < target:
                j = m - 1
                continue
            
            if nums[m] < target:
                i = m + 1
            else:
                j = m - 1

        return -1