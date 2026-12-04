class Solution(object):
    def removeDuplicates(self, nums):
        sorted_list = sorted(set(nums))
        k = len(sorted_list)

        nums[:] = sorted_list
        return k