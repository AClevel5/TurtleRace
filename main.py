#multiple instances of the same object
from turtle import Turtle, Screen
import random
screen = Screen()
# turtle = Turtle(shape="turtle")
colors = ["red", "green", "blue", "yellow", "orange", "brown"]
screen.setup(width=500, height=400)
user_bet = screen.textinput(title="Make your bet", prompt="Your bet").lower()
y_axis = -100
race_on = False
turtles = []
winner = ""
# def build_turtle(c, y, Turtle):
#     var_turtle = Turtle(shape="Turtle")
#     var_turtle.color(c)
#     var_turtle.penup()
#     var_turtle.goto(-230,y)


for color in colors:
    turtle = Turtle(shape="turtle")
    turtle.color(color)
    turtle.penup()
    turtle.goto(-230, y_axis)
    y_axis += 30
    turtles.append(turtle)

if user_bet:
    race_on = True

while race_on:
    for turtle in turtles:
        random_distance = random.randint(0,15)
        turtle.forward(random_distance)
        if turtle.xcor() > 230:
            race_on = False
            winning_color = turtle.pencolor()
            if winning_color == user_bet:
                print("You win!")
            else:
                print("You lose!")






screen.exitonclick()
