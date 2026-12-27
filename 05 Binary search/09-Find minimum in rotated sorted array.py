class Solution(object):
    def findMin(self, nums):
        Min=float('inf')
        l=0
        r=len(nums)-1
        while l<=r:
            m=(l+r)//2
            Min=min(Min,nums[m])
            if nums[l]<=nums[m]:
                Min=min(Min,nums[l])
                l=m+1
            if nums[m]<=nums[r]:
                Min=min(Min,nums[m])
                r=m-1
        return Min
obj=Solution()
arr=[4,5,6,1,2,3]
print(obj.findMin(arr))
#time complexity:-O(logn)
#space complexity:-O(1)

