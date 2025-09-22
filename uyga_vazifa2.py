def min(numbers):
    min_num = numbers[0]   
    for x in numbers:    
        if x < min_num:  
            min_num = x  
    return min_num

numbers = [25, 65, 34, 76, 250, 43, 55]
print(min(numbers))  