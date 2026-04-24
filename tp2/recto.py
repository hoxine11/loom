import turtle

t = turtle.Turtle()
t.speed(3)
t.pencolor("blue")
t.fillcolor("yellow")
rectangle = [(0,0), (0,200), (100,200), (100,0)]

t.penup()
t.goto(rectangle[0])
t.pendown()

t.goto(rectangle[1])
t.goto(rectangle[2])
t.goto(rectangle[3])
t.goto(rectangle[0])

t.penup()

turtle.done()