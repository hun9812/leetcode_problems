class Solution:
    def canPartition(self, nums: list[int]) -> bool:
        nums.sort(reverse = True)
        target = sum(nums)
        if target % 2 == 1:
            return False
        target = target//2

        if nums[0] > target:
            return False

        can_make = [False for _ in range(target + 1)]
        can_make[0] = True
        
        for i in range(len(nums)):
            tmp = []
            for j in range(len(can_make)):
                if can_make[j] == True:
                    if j+nums[i] <= target:
                        tmp.append(j+nums[i])
            for j in tmp:
                can_make[j] = True

        # print(can_make)

        if can_make[target] == True:
            return True
        else:
            return False
