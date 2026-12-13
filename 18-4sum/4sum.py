class Solution(object):
    def fourSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[List[int]]
        """
        n = len(nums)
        if n < 4:
            return []

        nums.sort()
        result = []

        for i in range(n - 3):
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            # Smallest and largest possible sums starting at i
            min_i = nums[i] + nums[i + 1] + nums[i + 2] + nums[i + 3]
            if min_i > target:
                break
            max_i = nums[i] + nums[n - 3] + nums[n - 2] + nums[n - 1]
            if max_i < target:
                continue

            for j in range(i + 1, n - 2):
                if j > i + 1 and nums[j] == nums[j - 1]:
                    continue

                # Smallest and largest possible sums starting at (i, j)
                min_j = nums[i] + nums[j] + nums[j + 1] + nums[j + 2]
                if min_j > target:
                    break
                max_j = nums[i] + nums[j] + nums[n - 2] + nums[n - 1]
                if max_j < target:
                    continue

                left, right = j + 1, n - 1
                two_sum_target = target - nums[i] - nums[j]

                while left < right:
                    pair_sum = nums[left] + nums[right]
                    if pair_sum < two_sum_target:
                        left += 1
                    elif pair_sum > two_sum_target:
                        right -= 1
                    else:
                        result.append([nums[i], nums[j], nums[left], nums[right]])
                        while left < right and nums[left] == nums[left + 1]:
                            left += 1
                        while left < right and nums[right] == nums[right - 1]:
                            right -= 1
                        left += 1
                        right -= 1

        return result