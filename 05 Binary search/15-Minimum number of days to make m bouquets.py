class Solution(object):
    def minDays(self, bloomDay, m, k):
        if m * k > len(bloomDay):
            return -1
        left=1
        right=max(bloomDay)
        mini=-1
        while left<=right:
            mid=(left+right)//2
            count=0
            b=0
            for i in bloomDay:
                if i<=mid:
                    count+=1
                    if count==k:
                        b+=1
                        count=0
                else:
                    count=0
            if b>=m:
                mini=mid
                right=mid-1
            else:
                left=mid+1
        return mini
obj=Solution()
b=[7,7,7,7,12,7,7]
print(obj.minDays(b,3,2))
#time complexity:-O(n log(max(b)))
#space complexity:-O(1)
#The first if condition is the edge case without that code works but it will not be complete optimal soln
#point to remember blooming day array means that particular flower bloom on that day until that it will not bloom