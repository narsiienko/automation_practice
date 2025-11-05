"""Task 1
Create a function that takes an integer as an argument and returns "Even"
for even numbers or "Odd" for odd numbers."""


def even_numbers(number: int):
    if number % 2 == 0:
        return "Even"
    else:
        return "Odd"


example = even_numbers(3)
print(example)

"""Task 2
In this simple assignment you are given a number and have to make it negative. 
But maybe the number is already negative?"""


def return_negative(to_minus):
    if to_minus > 0:
        return -to_minus
    else:
        return to_minus


to_do = return_negative(9)
print(to_do)

"""Task 3
You get an array of numbers, return the sum of all of the positives ones."""


def sum_numbers(list_of_numbers):
    result = 0
    for number in list_of_numbers:
        if number > 0:
            result += number
    return result


to_execute = sum_numbers([2, -1, 10])
print(to_execute)


"""Task 4
Create a function that always returns True / true for every item in a given list.
However, if an element is the word 'flick', switch to always returning the opposite boolean value."""


def flick_switch(lst):
    s = True
    list1 = []
    for i in lst:
        if i == 'flick':
            s = not s
        list1.append(s)

    return list1


example_variable = flick_switch([2, True, "flick", True, 10])
print(example_variable)

"""Task 5
Complete the solution so that it reverses the string passed into it.
'world'  =>  'dlrow'
'word'   =>  'drow'"""


def reverse_string(normal_string):
    return normal_string[::-1]


example = reverse_string("autumn")
print(example)

"""Task 6
We need a function that can transform a number (integer) into a string.
What ways of achieving this do you know?"""

# 1
def int_to_str(number):
    return str(number)

# 2
int_to_string = lambda x: str(x)

# 3
def from_int_to_str(number):
    return f"{number}"

"""Task 7
Complete the method that takes a boolean value and return a "Yes" string for true, 
or a "No" string for false."""


def true_false(argument: bool):
    if argument:
        return "Yes"
    else:
        return "No"


example = true_false(False)
print(example)

"""Task 8
Complete the square sum function so that it squares each number passed into 
it and then sums the results together."""


def square_number(some_list: list[int]):
    result = 0
    for numbers in some_list:
        result += numbers ** 2
    return result


to_try = square_number([1, 10, 2])
print(to_try)

"""Task 9
Your goal is to write a function that removes the first
and last characters of a string. You're given one parameter, the original string.
Important: Your function should handle strings of any length ≥ 2 characters. 
For strings with exactly 2 characters, return an empty string."""


def remove_characters(some_string: str):
    if len(some_string) <= 2:
        return ""
    else:
        return some_string[1:-1]


to_remove = remove_characters("summer")
print(to_remove)

"""Task 10
Given a number, find its opposite (additive inverse)."""


def opposite_numbers(number):
    if number >= 0:
        return -number
    else:
        return abs(number)


to_opposite = opposite_numbers(-1)
print(to_opposite)

"""Task 10
Write a function that accepts a non-negative integer n 
and a string s as parameters, and returns a string of s repeated exactly n times."""


def repeated_string(s, n):
    if n >= 0:
        return s * n


to_repeat = repeated_string("summer", 9)
print(to_repeat)

"""Task 11
Write a program that finds the summation of every number 
from 1 to num (both inclusive). The number will always be a positive integer 
greater than 0. Your function only needs to return the result, 
what is shown between parentheses in the example below is how you reach that 
result and it's not part of it, see the sample tests."""


def summation(number):
    total = 0
    for i in range(1, number + 1):
        if number > 0:
            total += i
    return total


to_summation = summation(5)
print(to_summation)

"""Task 12
Given an array of integers your solution should find the smallest integer."""

def smallest_int(some_int):
    result = some_int[0]
    for number in some_int:
        if number < result:
            result = number
    return result

to_smallest = smallest_int([2, 8, 9, 1])
print(to_smallest)


"""Task 13
Write a function that removes the spaces from the string, then return the resultant string."""


def remove_spaces(some_string):
    return some_string.replace(" ", "")


to_remove = remove_spaces(" iyo8 hup ")
print(to_remove)


"""Task 14
Consider an array/list of sheep where some sheep may be missing 
from their place. We need a function that counts the number of sheep 
present in the array (true means present)."""


def count_sheep(sheep_list):
    return sheep_list.count(True)


array1 = [
    True, True, True, False,
    True, True, True, True,
    True, False, True, False,
    True, False, False, True,
    True, True, True, True,
    False, False, True, True
]
to_count = count_sheep(array1)
print(to_count)

"""Task 15
Write a function to convert a name into initials. 
This kata strictly takes two words with one space in between them.
The output should be two capital letters with a dot separating them.

It should look like this:
Sam Harris => S.H
patrick feeney => P.F"""


def name_to_initials(name: str):
    initials = name.split(" ")
    return f"{initials[0][0].title()}" + "." + f"{initials[1][0].title()}"


to_initials = name_to_initials("Bobby Brown")
print(to_initials)
