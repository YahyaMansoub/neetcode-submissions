class Solution:
    def jump(self, nums: List[int]) -> int:
        res= curr = maxjump = 0


        for i in range(len(nums)-1):
            maxjump = max(maxjump, nums[i]+i)
            if i==curr:
                res +=1 
                curr = maxjump

        return res 





            