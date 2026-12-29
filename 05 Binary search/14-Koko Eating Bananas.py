class Solution(object):
    def minEatingSpeed(self, piles, h):
        left = 1
        right = max(piles)
        mini = -1

        while left <= right:
            k = (left + right) // 2
            add = 0

            for i in piles:
                add += (i + k - 1) // k

            if add <= h:
                mini = k
                right = k - 1
            else:
                left = k + 1

        return mini
                    
obj=Solution()
arr=[3,6,7,11]
print(obj.minEatingSpeed(arr,8))
#time complexity:-O(n log(max(piles)))
#space complexity:-O(1)
#To calculate the total hours required, divide each pile by the eating speed, round the result up to the nearest 
#integer, and add all the hours together.