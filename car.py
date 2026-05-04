class car:
    def __init__(self, color, year):
        self.color=color
        self.year=year
    
    def display(self):
        print("color is ",self.color)
        print("year is ",self.year)

c=car("blue",2019)
c.display()
print(c.color)
c.color="red"
c.display()