class Solution(object):
    def search(self, nums, target):
        l=0
        r=len(nums)-1
        while l<=r:
            m=(l+r)//2
            if nums[m]==target:
                return True
            if nums[l]==nums[m]==nums[r]:
                l=l+1
                r=r-1
            elif nums[l]<=nums[m]:
                if nums[l]<=target<=nums[m]:
                    r=m-1
                else:
                    l=m+1
            elif nums[m]<=nums[r]:
                if nums[m]<=target<=nums[r]:
                    l=m+1
                else:
                    r=m-1
        return False

obj=Solution()
arr=[1,0,1,1,1]
print(obj.search(arr,0))
#time complexity:-O(log(n))
#space complexity:-O(1)
