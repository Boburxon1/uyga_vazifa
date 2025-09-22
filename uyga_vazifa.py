def  max(numbers):
    max_num = numbers[0]   
    for num in numbers:    
        if num > max_num:  
            max_num = num  
    return max_num

numbers = [25, 65, 34, 76, 250, 43, 55]
print(max(numbers))  