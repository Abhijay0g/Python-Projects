import turtle
import math
import random

# Screen setup
screen = turtle.Screen()
screen.setup(1000, 1000)
screen.bgcolor("black")
screen.title("Dispersing Heart")
screen.tracer(0)

# Turtle setup
t = turtle.Turtle()
t.hideturtle()
t.speed(0)
t.penup()

scale = 1
particles = []

while True:
    t.clear()

    # Draw and update old particles
    new_particles = []

    for x, y, vx, vy, life in particles:
        x += vx
        y += vy
        life -= 1

        if life > 0:
            new_particles.append([x, y, vx, vy, life])

            t.goto(x, y)
            t.dot(max(1, life // 10), "darkred")

    particles = new_particles

    # Draw new heart
    for i in range(800):
        x = 16 * math.sin(math.radians(i)) ** 3
        y = (13 * math.cos(math.radians(i))
             - 5 * math.cos(math.radians(2 * i))
             - 2 * math.cos(math.radians(3 * i))
             - math.cos(math.radians(4 * i)))

        x *= 20 * scale
        y *= 20 * scale

        t.goto(x, y)
        t.dot(6, "red")

        # Create dispersing particles
        angle = random.uniform(0, 2 * math.pi)
        speed = random.uniform(0.5, 2)

        vx = math.cos(angle) * speed
        vy = math.sin(angle) * speed

        particles.append([x, y, vx, vy, 40])

    screen.update()

    scale += 0.02

    if scale > 2:
        scale = 1


    turtle.done()



    