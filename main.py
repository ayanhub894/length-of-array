def length_array(a): 
    if a == []: 
        return 0 
    else: 
        return 1 + length_array(a[1:]) 
    
a = [2,3,5,5,4,2] 
print(length_array(a))