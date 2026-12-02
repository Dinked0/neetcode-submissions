class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        # nums = sorted(nums)
        # n = len(nums)
        # for i in range(n-1):
        #     if nums[i] == nums[i+1]:
        #         return nums[i]
        # return -1
        # for i in range(n):
        #     for j in range(i+1, n):
        #         if nums[i] == nums[j]:
        #             return nums[i]
        # return -1 
        
        slow, fast = 0, 0
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast:
                break

        slow2 = 0
        while True:
            slow = nums[slow]
            slow2 = nums[slow2]
            if slow == slow2:
                return slow
