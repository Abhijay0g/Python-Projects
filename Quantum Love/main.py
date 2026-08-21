import turtle
import colorsys
import math
import sys

screen = turtle.Screen()
screen.setup(width=950, height=950)
screen.bgcolor("black")
screen.title("Quantum Love")
turtle.tracer(3)
t = turtle.Turtle()
t.speed(0)
t.width(1)
t.hideturtle()
hud = turtle.Turtle()
hud.hideturtle()    
hud.penup()
hud.speed(0)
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


is_paused = False
heart_beat_speed = 3.0
num_rings = 18
twist_factors = 1.2
mainfold_mode = 0
pallet_idx = 0
camara_distance = 420.0
master_time = 0.0
rot_x = 0.0
rot_y = 0.0
rot_z = 0.0 

turtle.done()