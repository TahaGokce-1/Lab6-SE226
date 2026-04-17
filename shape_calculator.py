import geometry_utils

print("Available shapes: circle, rectangle, triangle")
print("Available calculations: _area, _perimeter (e.g., circle_area)")

operation = input("Enter the operation you want to perform: ")

try:
    if operation == "circle_area":
        r = float(input("Enter radius: "))
        result = geometry_utils.circle_area(r)

    elif operation == "triangle_area":
        b = float(input("Enter base: "))
        h = float(input("Enter height: "))
        result = geometry_utils.triangle_area(b, h)

    elif operation == "rectangle_area":
        w = float(input("Enter width: "))
        h = float(input("Enter height: "))
        result = geometry_utils.rectangle_area(w, h)

    else:
        print("Invalid operation")
        exit()

    print("Result:", round(result, 2))

except ValueError as e:
    print("Input Error:", e)