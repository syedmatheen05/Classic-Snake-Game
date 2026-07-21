from turtle import Screen
from food import Food
from snake import Snake
import time
from score import Score
screen=Screen()
screen.tracer(0)
screen.bgcolor("black")
screen.setup(width=600,height=600)
screen.title("My Classic Snake game")

snake=Snake()
food=Food()
score= Score()

screen.listen()
screen.onkey(snake.up, "Up")
screen.onkey(snake.down, "Down")
screen.onkey(snake.right, "Right")
screen.onkey(snake.left, "Left")

game_is_on=True

while game_is_on:
    screen.update()
    time.sleep(0.1)
    snake.move()
    
    if snake.squares[0].distance(food) < 15:
        food.refresh()
        score.increase_score()
        snake.extend_snake()
    
    if snake.squares[0].xcor()>280 or snake.squares[0].ycor()>280 or snake.squares[0].xcor()<-280 or snake.squares[0].ycor()<-280:
        game_is_on=False
        score.game_over()

    for square in snake.squares[1:]:
        if snake.squares[0].distance(square)< 15:
            score.game_over()
            game_is_on=False

screen.exitonclick()