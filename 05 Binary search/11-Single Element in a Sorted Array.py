class Solution(object):
    def singleNonDuplicate(self, nums):
     
        left = 0
        right = len(nums) - 1

        while left < right:
            mid = (left + right) // 2

            if mid % 2 == 1:
                mid -= 1

            if nums[mid] == nums[mid + 1]:
                left = mid + 2
            else:
                right = mid

        return nums[left]
obj=Solution()
arr=[1,1,2,2,3,4,4,5,5]
print(obj.singleNonDuplicate(arr))
#time complexity:-O(log n)
#space complexity:-O(1)
#the below code also accepted by leetcode but time complexity doesn't matches though it is correct
              
"""     left=0
        nextofleft=1
        right=len(nums)-1
        prevofright=len(nums)-2
        if len(nums)==1:
            return nums[0]
        while left<=right:
            if nums[left]==nums[nextofleft] and nums[right]==nums[prevofright]:
                left=nextofleft+1
                right=prevofright-1
                nextofleft=left+1
                prevofright=right-1
            elif nums[left]!=nums[nextofleft]:
                return nums[left]
            else:
                return nums[right]"""
