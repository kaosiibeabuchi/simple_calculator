"""This module contains the calculator functions for the formulas square, tri, lazy caterer, and magic squares"""


def squareNums(n):
    """Calculates the square"""
    return n**2


def triNums(n):
    """Calculates the tri number"""
    return (n * (n + 1)) / 2


def lazyCaterer(n):
    """Calculates the lazy caterer number"""
    return (n**2 + n + 2) / 2


def magicSquares(n):
    """Calculates the magic squares number"""
    return (n * (n**2 + 1)) / 2


def hypotenuse(a, b):
    """Calculates the hypotenuse of a right triangle given the lengths of the other two sides"""
    return (a**2 + b**2) ** 0.5


def triArea(b, h):
    """Calculates the area of a triangle given the base and height"""
    return (b * h) / 2


def power(b, e):
    """Calculates the power of a number given the base and exponent"""
    return b**e


def run_calculator(input_formula, input_num):
    """Calls and returns results for the specified formulas"""
    calculator = [squareNums, triNums, lazyCaterer, magicSquares, hypotenuse, triArea, power]
    formula = calculator[input_formula - 1]
    return_result = formula(input_num)
    return return_result


class Calculator:
    @staticmethod
    def square(n):
        return squareNums(n)

    @staticmethod
    def tri(n):
        return triNums(n)

    @staticmethod
    def lazy_caterer(n):
        return lazyCaterer(n)

    @staticmethod
    def magic_square(n):
        return magicSquares(n)

    @staticmethod
    def hypotenuse(a, b):
        return (a**2 + b**2) ** 0.5

    @staticmethod
    def triangle_area(b, h):
        return triArea(b, h)

    @staticmethod
    def power(base, exp):
        return power(base, exp)


if __name__ == "__main__":
    print(
        "Choose which formula to use: 1 for square, 2 for tri, 3 for lazy caterer, 4 for magic squares"
    )
    input_formula = int(input())
    print(
        "Enter a number to calculate the square, tri, lazy caterer, and magic squares numbers"
    )
    input_num = int(input())

    result = run_calculator(input_formula, input_num)
    print(result)
