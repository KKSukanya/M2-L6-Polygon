# 1) Import turtle
import turtle

# 2) Set up screen
screen = turtle.Screen()
screen.bgcolor("orange")
screen.setup(width=600, height=600)

# 3) Create turtle object
polygon = turtle.Turtle()

# 4) Polygon details
num_sides = 6
side_length = 100
angle = 360.0 / num_sides

# 5) Draw polygon
for i in range(num_sides):
    polygon.forward(side_length)
    polygon.right(angle)

# 6) Keep window open
turtle.done()