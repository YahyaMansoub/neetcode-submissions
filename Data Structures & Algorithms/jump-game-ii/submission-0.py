class Solution:
    def jump(self, nums: List[int]) -> int:
        res, maxidx = 0 , 0 
       
        dp = [len(nums)]*len(nums)
        visited = [False]*len(nums)

        def dfs(idx):
            if idx == len(nums)-1:
                return 0 
            if visited[idx]:
                return dp[idx]

            else:
                visited[idx]=True
                for i in range(idx+1,min(idx+nums[idx]+1,len(nums))):
                    dp[idx]=min(dp[idx], dfs(i)+1)
                
                return dp[idx]
        return dfs(0)






            