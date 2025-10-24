def removeElement(nums,val):
    i=0
    while True:
        print(i)
        if i > len(nums)-1:
            break 
        if nums[i] != val:
            i= i+1
        else:
            del nums[i]

    print(nums)



removeElement([0,1,2,2,3,0,4,2],2)