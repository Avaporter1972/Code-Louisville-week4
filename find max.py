def find_max(numbers):
   
    if not numbers:
       return None
       
    current_max = numbers[0]
    
    for number in numbers:
        if number > current_max:
            current_max = number
    return current_max

numbers = [7,78,3,67,4,100,101.7]
print (find_max(numbers))   
    