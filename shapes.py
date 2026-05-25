import math


class Shapes:
    @staticmethod
    def circle_area(radius):
        return math.pi * radius ** 2

    @staticmethod
    def rectangle_area(width, height):
        return width * height

    @staticmethod
    def triangle_area(base, height):
        return 0.5 * base * height

    @staticmethod
    def sphere_volume(radius):
        return (4 / 3) * math.pi * radius ** 3

    @staticmethod
    def cylinder_volume(radius, height):
        return math.pi * radius ** 2 * height

    @staticmethod
    def cube_volume(side):
        return side ** 3

    @staticmethod
    def convert_to_meters(value, unit):
        """Переводит сантиметры в метры"""
        if unit == "см" or unit == "cm":
            return value / 100
        return value  # если метры