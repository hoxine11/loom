import turtle

t = turtle.Turtle()
t.speed(3)

def dessiner(points, couleur):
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


maison = [(-100,-100), (-100,50), (100,50), (100,-100)]


toit = [(-120,50), (0,150), (120,50)]


porte = [(-20,-100), (-20,-20), (20,-20), (20,-100)]


fenetre = [(40,-20), (40,20), (80,20), (80,-20)]

dessiner(maison, "lightblue")
dessiner(toit, "brown")
dessiner(porte, "darkred")
dessiner(fenetre, "white")

turtle.done()