# demo_classes.py

class Cat:
    def __init__(self,name,color):
        self.name = name
        self.color = color
        self.cuteness_level = 1
        
    def purr(self,cuteness_pts=10):
        self.cuteness_level += cuteness_pts
        
    def scratch(self,harshness=5):
        self.cuteness_level -= harshness
        
    def get_cuteness(self):
        return self.cuteness_level
        
my_cat = Cat("Arturo", "Gray")
print(my_cat.name)
print(my_cat.color)
print(my_cat.cuteness_level)
my_cat.purr()
my_cat.scratch(3)

print(my_cat.cuteness_level)

sweet_cat = Cat("Pinot", "White")
angry_cat = Cat("Rufus", "Black")
cats = [my_cat, sweet_cat, angry_cat]
cuteness_levels = [cat.get_cuteness() for cat in cats]
print(cuteness_levels)
    