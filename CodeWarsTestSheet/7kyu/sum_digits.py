# Write a function which takes a number as input and returns the sum of the absolute value of each of the number's decimal digits.
# For example: (Input --> Output)
# 10 --> 1
# 99 --> 18
# -32 --> 5

def sum_digits(number):
    converting_digits = [int(num) for num in str(abs(number))]
    total = sum(digit for digit in converting_digits)    
    return total
    pass