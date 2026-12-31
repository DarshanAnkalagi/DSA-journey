#This problem is based on painters partition
class Solution(object):
    def splitArray(self, nums, k):
        left=max(nums)
        right=sum(nums)
        ans=0
        while left<=right:
            mid=(left+right)//2
            painter=1
            add=0
            for i in nums:
                if add+i<=mid:
                    add=add+i
                else:
                    painter+=1
                    add=i
            if painter>k:#not possible soln
                left=mid+1
            else:#possible soln
                ans=mid
                right=mid-1
        return ans


obj=Solution()
arr=[1,2,3,4,5]
print(obj.splitArray(arr,2))
#time complexity:-O(n log max(n))
# #space complexity:-O(1)
#calculate the minimum time takes to paint and maximum time takes to paint based on that apply binary search