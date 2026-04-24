import turtle

t = turtle.Turtle()
t.speed(3)

def trace_face(points, couleur):
    t.fillcolor(couleur)
    t.penup()
    t.goto(points[0])
    t.pendown()
    t.begin_fill()
    
    for p in points[1:]:
        t.goto(p)
    t.goto(points[0])
    
    t.end_fill()
    t.penup()

M = []

rectangle = [(-100,-100), (-100,50), (100,50), (100,-100)]
triangle = [(-120,50), (0,150), (120,50)]
M.append((rectangle, "lightblue"))
M.append((triangle, "brown"))

for element in M:
    trace_face(element[0], element[1])

turtle.done()