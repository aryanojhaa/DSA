class Solution(object):
    def sortColors(self, nums):
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        z = o = t = 0
        for num in nums:
            if num == 0 :
                z += 1
            elif num == 1 :
                o += 1
            else :
                t += 1
            r = z 
            w = z + o
            b = z + o + t

        for i in range(len(nums)):
            if i < r  :
                nums[i] = 0
            if r <= i and i < w :
                nums[i] = 1
            if w <= i :
                nums[i] = 2



        