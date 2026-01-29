import  turtle

# Draws circle
t = turtle.Turtle()
t.circle(45)

t.penup()
t.goto(50,0)
t.pendown()

# Draws triangle
s = 3 #sides
l = 100 #length
a = 360/s #angle

for i in range(3):
    t.forward(l)
    t.left(a)

t.penup()
t.goto(175,0)
t.pendown()
#Draws pentagon
s = 5
l = 60
a = 360/s

for i in range(s):
    t.forward(l)
    t.left(a)

turtle.done()