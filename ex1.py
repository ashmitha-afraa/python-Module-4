import math

class cse:
    def __init__(self, r):
        self.r = r

    def mech(self):
        area = math.pi * self.r * self.r
        print("Area of circle:", area)

r = float(input("Enter radius: "))

obj = cse(r)
obj.mech()