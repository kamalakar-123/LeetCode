class Solution:
    def averageValue(self, nums: list[int]) -> int:
        res=0
        count=0
        for num in nums:
            if num%2==0 and num%3==0:
                res+=num
                count+=1
        if count==0:
            return 0
        else:
            return int(res/count)
