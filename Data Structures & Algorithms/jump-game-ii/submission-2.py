class Solution:
    def jump(self, nums: List[int]) -> int:
        res, maxidx = 0 , 0 
       
        dp = [len(nums)]*len(nums)

       
        dp[-1]=0
        for idx in range(len(nums)-2, -1 , -1):
            for i in range(idx+1,min(idx+nums[idx]+1,len(nums))):
                    dp[idx]=min(dp[idx], dp[i]+1)


        
        return dp[0]






            