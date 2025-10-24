def productExceptSelf(nums):
    
    
    if  nums.count(0) >1:
        if 0 in nums_set:
            return [0]*len(nums)
    
    product =1
    main_product = 1
    for i in nums:
        if i ==0:

            main_product=0
        else:
            product = product* i
    print(product)

    for i in range(len(nums)):
        if nums[i] ==0:
            nums[i] = product
        else:
            if main_product ==0:
                nums[i] = main_product
            else:
                nums[i] = product//nums[i]
    print(nums)


productExceptSelf([-1,0,1,2,3])
