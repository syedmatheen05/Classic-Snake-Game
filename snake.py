from turtle import Turtle
class Snake:
    def __init__(self):
        self.starting_positions=[(0,0),(-20,0),(-40,0)]
        self.squares=[]

        for position in self.starting_positions:
            self.add_square(position)

    def add_square(self,position):
        new_square=Turtle("square")
        new_square.penup()
        new_square.color("white")
        new_square.goto(position)
        self.squares.append(new_square)
    
    def extend_snake(self):
        self.add_square(self.squares[-1].position())

    def move(self):
        for square_num in range(len(self.squares)-1,0,-1):
            new_x, new_y= self.squares[square_num-1].xcor(),self.squares[square_num-1].ycor()
            self.squares[square_num].goto(new_x,new_y)
        self.squares[0].forward(20)
    def up(self):
        if self.squares[0].heading() != 270:
            self.squares[0].setheading(90)
    def down(self):
        if self.squares[0].heading() != 90:
            self.squares[0].setheading(270)
    def left(self):
        if self.squares[0].heading() != 0:
            self.squares[0].setheading(180)
    def right(self):
        if self.squares[0].heading() != 180:
            self.squares[0].setheading(0)

