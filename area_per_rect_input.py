#!/usr/bin/env python3
# created by: Nissi
# date: Sep, 2025
# This program calculates the area and perimeter of a rectangle
# with user input.


def main():
    # get the length
    length = int(input("Enter length of the rectangle (mm): "))

    # get the width
    width = int(input("Enter width of the rectangle (mm): "))

    # calculate the area
    area = length * width

    # calculate the perimeter
    perimeter = 2 * (length + width)

    # display Area and Perimeter
    print("Length =", length, "cm")
    print("Width =", width, "cm")
    print("Area =", area, "cm²")
    print("Perimeter =", perimeter, "cm")


if __name__ == "__main__":
    main()
