import math

# Rectangle Area
def calculate_area(length, width):
    return length * width

# Rectangle Perimeter
def calculate_perimeter(length, width):
    return 2 * (length + width)

# Program
def main():
    length = float(input("Length of rectangle: "))
    width = float(input("Width of the rectangle: "))

    area = calculate_area(length, width)
    perimeter = calculate_perimeter(length, width)

    print(f"Area = {area:.2f}")
    print(f"Perimeter = {perimeter:.2f}")

if __name__ == "__main__":
    main()