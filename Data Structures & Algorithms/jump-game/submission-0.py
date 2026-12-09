class Solution:
    def canJump(self, nums: List[int]) -> bool:
        
        maxidx = 0
        for i in range(len(nums)):
            if maxidx < i:
                return False 

            if maxidx >= len(nums)-1:
                return True 

            maxidx= max(maxidx, nums[i]+i)
            print(maxidx)

    

        return maxidx >=len(nums)-1
