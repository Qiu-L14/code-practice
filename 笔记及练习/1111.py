'''
给你一个 非空 整数数组 nums ，除了某个元素只出现一次以外，其余每个元素均出现两次。找出那个只出现了一次的元素。

你必须设计并实现线性时间复杂度的算法来解决此问题，且该算法只使用常量额外空间。
'''
'''
class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        num_dict = {}
        for i in nums:
            num_dict[i] = num_dict.get(i,0) + 1
        for num,count in num_dict.items():
            if count == 1:
                return num

异或
class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        result = 0
        for i in nums:
            result ^= i
        return result
        
'''
''''
给定一个大小为 n 的数组 nums ，返回其中的多数元素。多数元素是指在数组中出现次数 大于 ⌊ n/2 ⌋ 的元素。

你可以假设数组是非空的，并且给定的数组总是存在多数元素。
'''
# from typing import List
# class Solution:
#     def majorityElement(self, nums: list[int]) -> int:
#         num_dict = {}
#         for num in nums:
#             num_dict[num] = num_dict.get(num,0) + 1
#         for num ,count in num_dict.items():
#             if count > len(nums)/2:
#                 return num
'''
class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        candidate = nums[0]
        votes = 0
        for num in nums:
            if votes == 0:
                candidate = num
            if num == candidate:
                votes += 1
            else:
                votes -= 1
        return candidate
'''
'''
给定一个包含红色、白色和蓝色、共 n 个元素的数组 nums ，原地 对它们进行排序，使得相同颜色的元素相邻，并按照红色、白色、蓝色顺序排列。

我们使用整数 0、 1 和 2 分别表示红色、白色和蓝色。

必须在不使用库内置的 sort 函数的情况下解决这个问题。
'''
class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        for _ in range(len(nums)):
            for i in range(1,len(nums)):
                if nums[i-1] > nums[i]:
                    nums[i-1],nums[i] = nums[i] , nums[i-1]
        