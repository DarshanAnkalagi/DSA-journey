class Solution(object):
    def findKthPositive(self, arr, k):
        left=0
        right=len(arr)-1
        while left<=right:
            mid=(left+right)//2
            missing=arr[mid]-(mid+1)
            if missing<k:
                left=mid+1
            else:
                right=mid-1
        return left+k
obj=Solution()
arr=[2,3,4,7,11]
print(obj.findKthPositive(arr,5))
#time complexity:-O(log n)
#space complexity:-O(1)
#When the loop ends → left is the first valid position.
#Calculation of missing is the key point