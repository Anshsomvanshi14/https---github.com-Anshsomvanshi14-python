import turtle
import time

t = turtle.Turtle()
t.color("red")
t.speed(0)
turtle.bgcolor("black")
t.hideturtle()

while True:
    for size in [1, 1.2, 1.4, 1.2]:
        t.clear()
        t.penup()
        t.goto(0, -100 * size)
        t.pendown()
        t.begin_fill()
        t.setheading(140)
        t.forward(180 * size)
        t.circle(-90 * size, 200)
        t.left(120)
        t.circle(-90 * size, 200)
        t.forward(180 * size)
        t.end_fill()
        time.sleep(0.2)