class Solution(object):
    def pivotArray(self, nums, pivot):
        """
        :type nums: List[int]
        :type pivot: int
        :rtype: List[int]
        """
        smaller = []
        equal = []
        larger = []

        for i in range(len(nums)):
            if nums[i] < pivot:
                smaller.append(nums[i])
            elif nums[i] == pivot:
                equal.append(nums[i])
            elif nums[i] > pivot:
                larger.append(nums[i])
        return smaller + equal + larger                