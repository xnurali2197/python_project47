class Shape:
    def __init__(self):
        pass

    def area(self):
        pass

    def perimeter(self):
        pass


class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius * self.radius

    def perimeter(self):
        return 2 * 3.14 * self.radius


class Ellipse(Shape):
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def area(self):
        return 3.14 * self.a * self.b

    def perimeter(self):
        return 2 * 3.14 * ((self.a ** 2 + self.b ** 2) / 2) ** 0.5


def calculate_shape_properties(shape):
    print(f"Shape: {type(shape).__name__}")
    print(f"Area: {shape.area()}")
    print(f"Perimeter: {shape.perimeter()}")


rectangle = Rectangle(5, 10)
circle = Circle(7)
ellipse = Ellipse(3, 4)

calculate_shape_properties(rectangle)
calculate_shape_properties(circle)
calculate_shape_properties(ellipse)

shapes = [Rectangle(2, 3), Circle(4), Ellipse(5, 6)]
for shape in shapes:
    calculate_shape_properties(shape)
    print("------------")