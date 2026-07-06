class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dic={}
        res=[]
        for i in range(len(nums)):
            complement=target-nums[i]
            if complement in dic:
                res.extend([dic[complement],i])
            dic[nums[i]]=i
        return res