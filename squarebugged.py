import turtle
n = 3

box = turtle.Turtle()
box.speed(5)

# ---------------- BOX 1 ----------------
box.penup()
box.goto(-100, 100)   # start outer square corner
box.setheading(0)
box.pendown()

box.color("black","red")
box.begin_fill()

box.forward(200)
box.right(90)
box.forward(200)
box.right(90)
box.forward(200)
box.right(90)
box.forward(200)
box.right(90)

box.end_fill()


# ---------------- BOX 2 ----------------
box.penup()
box.goto(-60, 60)   # middle square centered
box.setheading(0)
box.pendown()

box.color("black","white")
box.begin_fill()

box.forward(120)
box.right(90)
box.forward(120)
box.right(90)
box.forward(120)
box.right(90)
box.forward(120)
box.right(90)

box.end_fill()


# ---------------- BOX 3 ----------------
box.penup()
box.goto(-30, 30)   # inner square centered
box.setheading(0)
box.pendown()

box.color("black","red")
box.begin_fill()

box.forward(60)
box.right(90)
box.forward(60)
box.right(90)
box.forward(60)
box.right(90)
box.forward(60)
box.right(90)

box.end_fill()

turtle.done()