from geometry import Circle, Triangle

# دائرة نصف قطرها 5
c = Circle(5)
print("Circle area:", c.area())

# مثلث بأضلاع 3, 4, 5
t = Triangle(3, 4, 5)
print("Triangle area:", t.area())
print("Is right triangle?", t.is_right_triangle())
