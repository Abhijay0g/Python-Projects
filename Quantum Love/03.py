import turtle
import math

screen = turtle.Screen()
screen.bgcolor("black")
screen.tracer(0)

t = turtle.Turtle()
t.hideturtle()
t.speed(0)

scale = 1
direction = 0.03

while True:
    t.clear()

    for i in range(720):
        x = 16 * math.sin(math.radians(i)) ** 3
        y = (13 * math.cos(math.radians(i))
             - 5 * math.cos(math.radians(2 * i))
             - 2 * math.cos(math.radians(3 * i))
             - math.cos(math.radians(4 * i)))

        x *= 20 * scale
        y *= 20 * scale

        t.penup()
        t.goto(x, y)
        t.dot(6, "red")

    screen.update()

    scale += direction

    if scale > 1.2:
        direction = -0.03
    elif scale < 0.8:
        direction = 0.03