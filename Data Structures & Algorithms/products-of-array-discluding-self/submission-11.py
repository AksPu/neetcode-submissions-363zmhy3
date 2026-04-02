class Solution: # prefix and suffix algorithm
#from one side of the array multiply the numbers for the prefix, from the other side for suffixes
#multiply prefix and suffix for each position
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefixArr = [None] * len(nums) #prefix and also solution array
        prefixArr[0] = 1 #prefix of first element will be 1
        sufproduct = 1 #suffix of last element will be 1
        for i in range(1, len(nums)): #iterate through array, compunding the prefixes and assigning to each index
            prefixArr[i] = prefixArr[i-1] * nums[i-1]
        for j in reversed(range(len(nums)-1)): #do the same thing with suffix from the back, but instead of putting in its own array
        #directly multiply with prefix and put in the solution array
            sufproduct = sufproduct * nums[j+1]
            prefixArr[j] = prefixArr[j] * sufproduct
        return prefixArr
# O(n) time, O(n) space