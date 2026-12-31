class Solution(object):
    def findPeakElement(self, nums):
        left=0
        right=len(nums)-1
        peak=0
        while left<right:
            mid=(left+right)//2
            if nums[mid]<=nums[mid+1]:
                left=mid+1
            else:
                right=mid
        return right
obj=Solution()
arr=[1,2,3,1]
print(obj.findPeakElement(arr))
#time complexity:-O(logn)
#space complexity:-O(1)

