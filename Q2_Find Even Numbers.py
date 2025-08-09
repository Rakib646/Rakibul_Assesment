
def get_even_numbers(numbers: list) -> list:
    even_numbers = []
    for number in numbers:
        if number % 2 == 0:
            even_numbers.append(number)
    return even_numbers

input_numbers = [1, 2, 3, 4, 5, 6]
output_numbers = get_even_numbers(input_numbers)
print(f"Even numbers: {output_numbers}")    #output: [2, 4, 6]