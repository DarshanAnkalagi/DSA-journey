class Solution(object):
    def shipWithinDays(self, weights, days):
        left=max(weights)
        right=sum(weights)
        mini=float('inf')
        while left<=right:
            mid=(left+right)//2
            dayStarts=1
            add=0
            for i in weights:
                if add+i<=mid:
                    add+=i
                else:
                    dayStarts+=1
                    add=i
            if dayStarts>days:
                left=mid+1
            else:
                mini=min(mini,mid)
                right=mid-1
        return mini
obj=Solution()
weights=[1,2,3,4,5,6,7,8,9,10]
print(obj.shipWithinDays(weights,5))
#time complexity:-O(n log(max(sum-max(weights)+1)))
#space complexity:-O(1)
#daystarts is to count each day starting point which is main agenda of the problem