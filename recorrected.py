import turtle

b = turtle.Turtle()

# box1
b.color("black","red")
b.begin_fill()
b.forward(300)
b.right(90)


b.forward(300)
b.right(90)


b.forward(300)
b.right(90)


b.forward(300)
b.right(90)
b.end_fill()

# box2
b.color("black","white")





b.penup()


b.forward(50)
b.begin_fill()

b.right(90)
b.forward(50)

b.left(90)
b.forward(200)

b.right(90)
b.forward(200)

b.right(90)
b.forward(200)

b.right(90)
b.forward(200)
b.pendown()
b.end_fill()

# box3

b.color("black","red")

b.right(90)
b.forward(50)

b.begin_fill()

b.penup()

b.right(90)
b.forward(150)

b.left(90)
b.forward(100)

b.left(90)
b.forward(100)

b.left(90)
b.forward(100)

b.pendown()

b.end_fill()




turtle.done()
