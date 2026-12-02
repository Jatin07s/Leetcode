class Solution(object):
    def sortColors(self, nums):
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        lo = 0
        hi = n-1

        def partition(nums , lo , hi):
            pivot = nums[hi]
            pos = lo-1
            for j in range(lo,hi):
                if nums[j] <= pivot:
                    pos += 1
                    nums[j] , nums[pos] = nums[pos] , nums[j]
            nums[pos+1] , nums[hi] = nums[hi] , nums[pos+1]        
            return pos+1   

        def quick_sort(nums,lo,hi):
            if lo < hi:
                p = partition(nums,lo,hi)

                quick_sort(nums,lo,p-1)
                quick_sort(nums,p+1,hi)

        quick_sort(nums,lo,hi)                