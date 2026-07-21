from turtle import Turtle
from random import randint
class Food(Turtle):
    def __init__(self, shape = "circle", undobuffersize = 1000, visible = True):
        super().__init__(shape, undobuffersize, visible)
        self.penup()
        self.speed("fastest")
        self.color("blue")
        self.refresh()
            
    def refresh(self):
        self.shapesize(stretch_len=0.6,stretch_wid=0.6)
        self.goto(randint(-280,280),randint(-280,280))