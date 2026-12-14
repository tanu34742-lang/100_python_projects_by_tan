class Solution(object):
    def missingNumber(self, nums):
        n=len(nums)
        total=n*(n+1)//2
        sum1=sum(nums)
        return total-sum1

        
