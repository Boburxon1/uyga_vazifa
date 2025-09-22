def toqlar(numbers):
    lst = []
    for number in numbers:
        if number % 2 !=0:
            lst.append(number)
    return lst
numbers = [25, 65, 34, 76, 250, 43, 55]
print(toqlar(numbers))