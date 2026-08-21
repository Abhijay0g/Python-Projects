import turtle
import math
import colorsys

# Screen setup
screen = turtle.Screen()
screen.bgcolor("black")
screen.setup(900, 900)
screen.title("Quantum Heart")

t = turtle.Turtle()
t.speed(0)
t.hideturtle()
t.width(2)

turtle.tracer(0)

# Draw glowing heart
for i in range(720):
    hue = i / 720
    color = colorsys.hsv_to_rgb(hue, 1, 1)

    x = 16 * math.sin(math.radians(i)) ** 3
    y = (13 * math.cos(math.radians(i))
         - 5 * math.cos(math.radians(2 * i))
         - 2 * math.cos(math.radians(3 * i))
         - math.cos(math.radians(4 * i)))

    x *= 20
    y *= 20

    t.penup()
    t.goto(x, y)
    t.pendown()
    t.dot(6, color)

# Quantum rings
for ring in range(12):
    for angle in range(360):
        hue = (angle / 360 + ring * 0.08) % 1
        color = colorsys.hsv_to_rgb(hue, 1, 1)

        r = 120 + ring * 10
        x = r * math.cos(math.radians(angle))
        y = r * math.sin(math.radians(angle))

        t.penup()
        t.goto(x, y)
        t.pendown()
        t.dot(2, color)

    turtle.update()

turtle.done()