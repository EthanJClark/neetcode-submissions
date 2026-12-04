class Solution:
    def search(self, nums: List[int], target: int) -> int:
        return self.recurse(0, len(nums)-1, nums, target)

    
    def recurse(self, lo, hi, nums, target):
        if lo > hi:
            return -1

        mid = lo + (hi - lo)//2


        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            return self.recurse(mid+1, hi, nums, target)
        elif nums[mid] > target:
            return self.recurse(lo, mid-1, nums, target)