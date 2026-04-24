import turtle
import time

t = turtle.Turtle()
t.speed(0)
turtle.tracer(0)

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

def dessiner_maison(decalage_x):
    maison = [(-100+decalage_x,-100), (-100+decalage_x,50),
              (100+decalage_x,50), (100+decalage_x,-100)]

    toit = [(-120+decalage_x,50), (0+decalage_x,150),
            (120+decalage_x,50)]

    porte = [(-20+decalage_x,-100), (-20+decalage_x,-20),
             (20+decalage_x,-20), (20+decalage_x,-100)]

    fenetre = [(40+decalage_x,-20), (40+decalage_x,20),
               (80+decalage_x,20), (80+decalage_x,-20)]

    dessiner(maison, "lightblue")
    dessiner(toit, "brown")
    dessiner(porte, "darkred")
    dessiner(fenetre, "white")

for x in range(-200, 201, 5):
    t.clear()
    dessiner_maison(x)
    turtle.update()
    time.sleep(0.02)

turtle.done()