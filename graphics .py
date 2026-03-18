import turtle

screen = turtle.Screen()
screen.setup(200, 200)

t = turtle.Turtle()
t.speed(0)
t.penup()

size = 200
colors = ["red", "white", "red", "white", "red"]

for color in colors:
    t.goto(-size/2, size/2)
    t.pendown()
    t.fillcolor(color)
    t.begin_fill()

    for i in range(4):
        t.forward(size)
        t.right(90)

    t.end_fill()
    t.penup()

    size -= 40   # shrink square

turtle.done()