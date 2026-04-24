import turtle

t = turtle.Turtle()
t.speed(3)

def dessiner(points):
    t.penup()
    t.goto(points[0])
    t.pendown()
    t.begin_fill()
    t.goto(points[1])
    t.goto(points[2])
    t.goto(points[3])
    t.goto(points[0])
    t.end_fill()
    t.penup()

t.pencolor("black")
t.fillcolor("lightblue")

rect1 = [(0,0), (0,200), (100,200), (100,0)]
rect2 = [(150,0), (150,150), (300,150), (300,0)]
rect3 = [(-200,-50), (-200,100), (-100,100), (-100,-50)]

dessiner(rect1)
dessiner(rect2)
dessiner(rect3)

turtle.done()