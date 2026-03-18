import turtle
n = 3

box = turtle.Turtle()


box.speed(5)


# box 1 
box.color("black","red")
box.begin_fill()

box.forward(100)
box.right(90)
box.forward(100)
box.right(90)
 
box.forward(100)
box.right(90)
 
box.forward(100)
box.right(90)
box.end_fill()
 

# box 2

box.color("black","red")

box.begin_fill()



box.up()
box.forward(200)
box.pendown()


box.right(90)
box.forward(200)

box.right(90)
box.forward(300)

box.right(90)
box.forward(300)

box.right(90)
box.forward(300)

box.right(90)
box.forward(100)

box.end_fill() 

# box 3
box.color("black","white")

box.begin_fill()


box.up()
box.right(90)
box.forward(50)
box.pendown()


box.left(90)
box.forward(150)


box.right(90)
box.forward(200)


box.right(90)
box.forward(200)



box.right(90)
box.forward(200)

box.right(90)
box.forward(50)


box.end_fill() 
 


 


turtle.done()