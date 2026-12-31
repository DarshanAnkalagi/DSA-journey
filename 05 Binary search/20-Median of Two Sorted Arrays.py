class Solution(object):
    def findMedianSortedArrays(self, nums1, nums2):
        n1=len(nums1)
        n2=len(nums2)
        if n1>n2:
            return Solution().findMedianSortedArrays(nums2,nums1)
            
        left=0
        right=n1
        median=0.0
        while left<=right:
            cut1=(left+right)//2
            cut2=(n1+n2+1)//2-cut1
            if cut1==0:
                l1=float('-inf')
            else:
                l1=nums1[cut1-1]
            if cut2==0:
                l2=float('-inf')
            else:
                l2=nums2[cut2-1]
            if cut1==n1:
                r1=float('inf')
            else:
                r1=nums1[cut1]
            if cut2==n2:
                r2=float('inf')
            else:
                r2=nums2[cut2]
            if l1<=r2 and l2<=r1:
                if (n1+n2)%2==0:
                    median=(max(l1,l2)+min(r1,r2))/2.0
                else:
                    median=max(l1,l2)
                break
            elif  l1>r2:
                right=cut1-1
            else:
                left=cut1+1
        return median            
obj=Solution()
nums1=[1,2,3,4,9,11]
nums2=[7,12,14,15]
print(obj.findMedianSortedArrays(nums1,nums2))
#time complexity:-O(log(n1+n2))
#space complexity:-O(1)
#calculate the partition of both 
#Binary search only on the smaller array to get partition 1
#using partition 1 and total number of lement calculate partition 2
