nums = [1, 2, 4, 5, 6, 7]

for num in range(0, len(nums)):
    if nums[num] % 2 == 0:
        nums[num] = "Even"

print(nums)
