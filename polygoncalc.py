class Shapes:
    def area(self):
        pass

class Rectangle(Shapes):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self): 
        return self.length * self.width
    
class Square(Shapes):
    def __init__(self, sidelength):
        self.sidelength = sidelength

    def area(self):
        return self.sidelength * self.sidelength
    
class Triangle(Shapes):
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        return 1/2 * self.base * self.height
    
rect = Rectangle(12, 23)
print(f"Area of the rectangle is: ", rect.area())

sq = Square(5)
print(f"Area of the Sqaure is: ", sq.area())

tri = Triangle(20, 40)
print(f"Area of the triangle is: ", tri.area())