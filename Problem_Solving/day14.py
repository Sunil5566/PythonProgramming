
def containsDuplicate(nums):
    frequency = {}
    for n in nums:
        if n not in frequency:
            frequency[n] = 1
        else:
            frequency[n] +=1

    for key,value in frequency.items():
        print(f"{key}: {value}")        
        
    for count in frequency.values():
        if count > 1:
            return True
    return False      

print(containsDuplicate([1,2,3,4])) #False         
    
    
    





