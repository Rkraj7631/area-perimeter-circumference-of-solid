import math
class Shape:
    def __init__(self):
        self.shape=None

    def get_data(self):
        self.shape=input("Enter Shape Name square / rectnagele / polygon / triangle / circle :").lower()

        if self.shape=="square":
            self.length=float(input("Enter length the side of square : "))

        elif self.shape=="rectangle":
            self.length=float(input("Enter length of rectangle : "))
            self.width=float(input("Enter width of rectangle : "))

        elif self.shape=="triangle":
            self.a=float(input("Enter length a side of triangle : "))
            self.b=float(input("Enter length b side of triangle : "))
            self.c=float(input("Enter length c side of triangle : "))

        elif self.shape=="polygon":
            self.side=int(input("Enter side of polygon : "))
            self.sidel=float(input("Enter length the side of polygon : "))

        elif self.shape=="circle":
            self.radius=float(input("Enter radius of circle : "))

        else:
            return "Invalid Shape Input"


    def area(self):
        if self.shape=="square":
            return self.length**2
        
        elif self.shape=="rectangle":
            return self.length*self.width

        elif self.shape=="triangle":
            s=(self.perimeter()/2)
            return math.sqrt(s*(s-self.a)*(s-self.b)*(s-self.c))

        elif self.shape=="polygon":
            #return (1/4)*self.side*(self.sidel**2)*(1/math.tan*(math.pi/self.side)) "math.tan is a function so not use multiply sign."
            return (1/4)*self.side*(self.sidel**2)*(1 / math.tan(math.pi/self.side))

        elif self.shape=="circle":
            return 3.14*(self.radius**2)

    def perimeter(self):
        if self.shape=="square":
            return 4*self.length
        
        elif self.shape=="rectangle":
            return 2*(self.length+self.width)

        elif self.shape=="triangle":
            return self.a+self.b+self.c

        elif self.shape=="polygon":
            return self.side*self.sidel
        
        else:
            return "Not Applicable"
        
        
    def circumference(self):
        if self.shape=="circle":
            return 2*3.14*self.radius
        
        else:
            return "Not Applicable"

    def display(self):
        print(f"Area of {self.shape} = {self.area()}")
        print(f"perimeter of {self.shape} = {self.perimeter()}")
        print(f"circumference of {self.shape} = {self.circumference()}")

s=Shape()
s.get_data()
s.display()
