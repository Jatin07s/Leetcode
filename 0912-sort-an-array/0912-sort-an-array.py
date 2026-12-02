# class Solution(object):
#     def sortArray(self, nums):
#         """
#         :type nums: List[int]
#         :rtype: List[int]
#         """
#         n = len(nums)
#         lo = 0
#         hi = n-1

#         def partition(nums,lo,hi):
#             rand = random.randint(lo,hi)
#             nums[rand] , nums[hi] = nums[hi] , nums[rand]


#             pivot = nums[hi]    
#             pos = lo-1
#             for j in range(lo,hi):
#                 if nums[j] <= pivot:
#                     pos += 1
#                     nums[pos] , nums[j] = nums[j] , nums[pos]
#             nums[pos+1] , nums[hi] = nums[hi] , nums[pos+1]        
#             return pos+1

#         def quick_sort(nums,lo,hi):
#             if lo<hi:
#                 p = partition(nums,lo,hi)

#                 quick_sort(nums,lo,p-1)
#                 quick_sort(nums,p+1,hi)

#         quick_sort(nums,lo,hi) 
#         return nums                   





class Solution(object):
    def sortArray(self, nums):
        def merge_sort(arr):
            if len(arr) <= 1:
                return arr

            mid = len(arr) // 2

            left = merge_sort(arr[:mid])
            right = merge_sort(arr[mid:])

            result = []
            i = 0
            j = 0

            while i < len(left) and j < len(right):
                if left[i] <= right[j]:
                    result.append(left[i])
                    i += 1
                else:
                    result.append(right[j])
                    j += 1

            result.extend(left[i:])
            result.extend(right[j:])

            return result

        return merge_sort(nums)