import math

# Circle Area
def calculate_area(radius):
    return math.pi * radius ** 2

# Circle Perimeter
def calculate_perimeter(radius):
    return 2 * math.pi * radius

# Program
def main():
    radius = float(input("Radius of the circle: "))

    area = calculate_area(radius)
    perimeter = calculate_perimeter(radius)

    print(f"Area = {area:.2f}")
    print(f"Perimeter = {perimeter:.2f}")

if __name__ == "__main__":
    main()