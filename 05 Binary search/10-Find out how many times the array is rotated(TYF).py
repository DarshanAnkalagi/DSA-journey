class Solution:
    def findKRotation(self, nums):
        left=0
        right=len(nums)-1
        Min=float('inf')
        while left<=right:
            mid=(left+right)//2
       
            if nums[left]<nums[mid]:
                Min=min(Min,nums[left])
                left=mid+1
            else:
                Min=min(nums[mid],Min)
                right=mid-1
        return nums.index(Min)

obj=Solution()
nums=[5,6,7,8,0,1,2,3]
print(obj.findKRotation(nums))
#time complexity:-O(log n)
#space complexity:-O(1)
# in the above code first if statement can also be less than or equal to evaluavate the condition such as left==mid
# or else that condition is evaluavted n else part, bothb give same results
