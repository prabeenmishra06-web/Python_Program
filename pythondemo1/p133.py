class Square:
 def __init__(self,S):
    self.side = S 
 def show(self):
    print("square side =",self.side)
 def area(self):
    print("area of square =",self.side*self.side) 
 def perimeter(self):
    return 4 * self.side
s = Square(2)  
s.show()
s.area()
print("perimeter of square =", s.perimeter())
s1 = Square(5) 
s1.show()
s1.area()
print("perimeter of square =", s1.perimeter())