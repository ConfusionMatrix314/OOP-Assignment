import math

# Triangle Perimeter
def calculate_perimeter(a, b, c):
    return a + b + c

# Triangle Area
def calculate_area(a, b, c):
    s = (a + b + c) / 2  # semi-perimeter
    area = math.sqrt(s * (s - a) * (s - b) * (s - c))
    return area

# Program
def main():
    a = float(input("Length of side a: "))
    b = float(input("Length of side b: "))
    c = float(input("Length of side c: "))

    perimeter = calculate_perimeter(a, b, c)
    area = calculate_area(a, b, c)

    print(f"Perimeter = {perimeter:.2f}")
    print(f"Area = {area:.2f}")

# Run the program
if __name__ == "__main__":
    main()