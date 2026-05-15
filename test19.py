import turtle
screen = turtle.Screen()
screen.bgcolor("black")
t = turtle.Turtle() 
t.speed(0)
t.width(2)
colors = ["red", "blue", "green","cyan", "yellow", "purple", "orange"]
for i in range(300):
    t.color(colors[i%7])
    t.forward(i*2)
    t.left(59)
    for j in range(6):
        t.circle(20)
        t.left(60)
turtle.done()