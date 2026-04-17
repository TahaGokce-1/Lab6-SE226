from data_package import *

try:
    data = input("Enter a comma-separated list of numbers (e.g., 12, 5, 12, 8 , 21): ")

    parts = data.split(",")
    parts = strip_whitespaces(parts)

    numbers = []
    for p in parts:
        numbers.append(float(p))

    numbers = remove_duplicates(numbers)

    print("Cleaned and unique data:", numbers)
    print("--------------------")

    print("Mean: {:.2f}".format(calculate_mean(numbers)))
    print("Maximum:", find_maximum(numbers))
    print("Minimum:", find_minimum(numbers))

except:
    print("Data Error: Please make sure you only enter numbers separated by commas.")