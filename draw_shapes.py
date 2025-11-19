# by Kami Bigdely
# Extract superclass.

class Shape:
    
    def __init__(self, visible = True):
        self.visible = visible
    
    def display(self):
        if self.visible:
            self._draw()
    
    def _draw(self):
        raise NotImplementedError("Subclasses must implement _draw method")
    
    def set_visible(self, is_visible):
        self.visible = is_visible
    
    def hide(self):
        self.visible = False
    
    def make_visible(self):
        self.visible = True
    
    def get_center(self):
        raise NotImplementedError("Subclasses must implement get_center method")


class Circle(Shape):
    
    def __init__(self, x, y, r, visible = True):
        super().__init__(visible)
        self.center_x = x
        self.center_y = y
        self.r = r
    
    def _draw(self):
        print('drew the circle.')
    
    def get_center(self):
        return self.center_x, self.center_y
    
    
class Rectangle(Shape):
    
    def __init__(self, x, y, width, height, visible = True):
        super().__init__(visible)
        self.x = x
        self.y = y
        self.width = width
        self.height = height
    
    def _draw(self):
        print('drew the rectable.')
    
    def get_center(self):
        return self.x + self.width/2, \
               self.y + self.height/2 



if __name__ == "__main__":
    circle = Circle(0,0,10, False)
    circle.set_visible(True)
    circle.display()
    print('center point',circle.get_center())

    rect = Rectangle(10, 10, 20, 5)
    rect.hide()
    rect.display()
    rect.make_visible()
    rect.display()
    print('center point',rect.get_center())