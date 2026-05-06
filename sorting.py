# Bubble Sort

nums = [5, 2, 9, 1, 3]

for i in range(len(nums)):
    for j in range(len(nums) - 1):
        if nums[j] > nums[j + 1]:
            # swap
            nums[j], nums[j + 1] = nums[j + 1], nums[j]

print("Sorted list:", nums)
