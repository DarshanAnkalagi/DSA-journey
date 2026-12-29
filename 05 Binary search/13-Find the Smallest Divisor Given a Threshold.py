class Solution(object):
    def smallestDivisor(self, nums, threshold):
        left=1
        right=max(nums)
        ans=-1
        while left<=right:
            mid=(left+right)//2
            add=0
            for i in nums:
                add+=(i+mid-1)//mid
            if add<=threshold:
                ans=mid
                right=mid-1
            else:
                left=mid+1
        return ans
obj=Solution()
arr=[1,2,3,9]
print(obj.smallestDivisor(arr,5))
#time complexity:-o(nlog(max(arr)))
#space complexity;-O(1)
# Smaller divisor → Larger sum.
# Larger divisor → Smaller or equal sum.
# Valid divisor → Search left for a smaller answer.
# Invalid divisor → Search right for a larger divisor.