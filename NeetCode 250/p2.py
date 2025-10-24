def contains_duplicates(nums):
    for item in nums:
        if nums.count(item)>1:
            return True
    return False

print(contains_duplicates([1,2,3,4]))