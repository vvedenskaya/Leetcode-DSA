#Max Consecutive Ones
# Given a binary array nums, return the maximum number of consecutive 1's in the array.

class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:

        count = 0
        max_count = 0
        

        for num in nums:
            if num == 1:
                count += 1
                max_count = max(count, max_count)
            else:
                count = 0
        return max_count
    
if __name__ == "__main__":
    nums = [1, 1, 0, 1, 1, 1]
    sol = Solution()
    print(sol.findMaxConsecutiveOnes(nums))


#Find Numbers with Even Number of Digits	

class Solution(object):
    def findNumbers(self, nums):
    #     count = 0

    #     for num in nums:
    #         if len(str(abs(num))) % 2 == 0:
    #             count += 1
    #     return count


        count = 0
        for num in nums:
            temp = abs(num)
            digits = 0
            if temp == 0:
                digits = 1
            while temp > 0:
                temp = temp // 10
                digits += 1
            if digits % 2 == 0:
                count += 1
        return count


 
    
if __name__ == "__main__":
    nums = [12, 122, 0, 12, 1, 1222]
    sol = Solution()
    print(sol.findNumbers(nums))

#Squares of a Sorted Array
# Given an integer array nums sorted in non-decreasing order, return an array of the squares of each number sorted in non-decreasing order.
class Solution(object):
    def sortedSquares(self, nums: list[int]) -> list[int]:
        n = len(nums)
        res = [0] * n
        l = 0
        r = n - 1

        for i in range (n-1,-1, -1):
            if abs(nums[l]) > abs(nums[r]):
                res[i] = nums[l] ** 2
                l += 1
            else:
                res[i] = nums[r] ** 2
                r -= 1
        return res
        
if __name__ == "__main__":
    nums = [-1, 0, 2, 2, 14]
    sol = Solution()
    print(sol.sortedSquares(nums))


#Duplicate Zeros
#Given a fixed-length integer array arr, duplicate each occurrence of zero, shifting the remaining elements to the right.
class Solution(object):
    def duplicateZeros(self, arr: list[int]) -> None:
        n = len(nums)
        zeros = arr.count(0)
        i = n - 1
        j = n - 1 + zeros

        while i >= 0:
            if j < n:
                arr[j] = arr [i]
            if arr[i] == 0:
                j -= 1
                if j < n:
                    arr[j] = 0
            i -= 1
            j -= 1

if __name__ == "__main__":
    nums = [-1, 0, 2, 2, 14, 0]
    sol = Solution()
    sol.duplicateZeros(nums)
    print(nums)

#Merge sorted array
# You are given two integer arrays nums1 and nums2, sorted in non-decreasing order, and two integers m and n, representing the number of elements in nums1 and nums2 respectively.
# Merge nums1 and nums2 into a single array sorted in non-decreasing order.
# The final sorted array should not be returned by the function, but instead be stored inside the array nums1. To accommodate this, nums1 has a length of m + n, where the first m elements denote the elements that should be merged, and the last n elements are set to 0 and should be ignored. nums2 has a length of n.

class Solution(object):
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        x = m - 1
        y = n - 1

        for z in range (m + n - 1, - 1, - 1):
            if x < 0:
                nums1[z] = nums2[y]
                y -= 1
            elif y < 0:
                break
            elif nums1[x] > nums2[y]:
                nums1[z] = nums1[x]
                x -= 1
            else:
                nums1[z] = nums2[y]
                y -= 1
if __name__ == "__main__":
    nums1 = [1,2,4, 0, 0, 0]
    nums2 = [8, 10, 12]
    m = 3
    n = 3
    sol = Solution()
    sol.merge(nums1, m, nums2, n)
    print(nums1)










    
