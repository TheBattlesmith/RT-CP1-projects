# Roman Torres, Period 1, Maze generator

import turtle as t
import random

# getting the rows and columns numbers

rows = 10
columns = 10

pen = t.Turtle()
pen.shape("square")
pen.pencolor("black")
pen.speed(0)


# Making the pen


def border_setup():
    border = t.Turtle()
    border.pensize(50)
    border.teleport(-275, 275)
    border.forward(600)
    border.right(90)
    border.forward(600)
    border.right(90)
    border.forward(600)
    border.right(90)
    border.forward(600)



def sectors():
    master = [[],[],[],[],[],[],[],[],[],[]]
    for i in range(rows):

        rows_list = i - 1

        for i in range(columns):
            spot = random.randint(0,1)

            if master[rows_list] == 1:
                master[rows_list].append(0)
            else:
                master[rows_list].append(spot)
    
    for i in master:
        for s in range(1, 11):
            if master[s] == 1 and master[s-1] == 1 and master[s+1] == 1:
                master[s].replace(1,0)
    for i in master:
        for s in range(1,11):
            if master[s] == 0 and master[s-1] == 0 and master[s+1] == 0:
                master[s].replace(0,1)
    print(master)
    return master
        

def square(p,c):
    p.fillcolor(c)
    p.begin_fill()
    for i in range(4):
        p.forward(50)
        p.left(90)
    p.end_fill()
    






def draw(master):
    for i in range(rows+1):
        pen.penup()
        pen.goto(-250, 200 - (i * 50))
        pen.setheading(0)
        rows_list = i - 1  
        for i in master[rows_list]:
            if i == 0:
                pen.penup()
                pen.forward(50)
            elif i == 1:
                pen.pendown()
                square(pen, "black")
                pen.forward(50)

def path():
    pen.penup()
    pen.goto(-250,300)
    pen.color("white")
    pen.pendown()

    pen.setheading(270)
    for i in range(1,6):
        square(pen, "white")
        pen.forward(50)

    pen.setheading(0)
    for i in range(5):
        square(pen,"white")
        pen.forward(50)

    pen.setheading(90)
    for i in range(2):
        square(pen,"white")
        pen.forward(50)
    pen.backward(50)

    pen.setheading(0)
    for i in range(4):
        square(pen,"white")
        pen.forward(50)
    pen.backward(50)

    pen.setheading(270)
    for i in range(5):
        square(pen, "white")
        pen.forward(50)

    pen.setheading(0)
    for i in range(2):
        square(pen, "white")
        pen.forward(50)

    pen.setheading(270)
    for i in range(8):
        square(pen,"white")
        pen.forward(50)



border_setup()
# building the master list

master = sectors()

# Calling the master list and drawing 

draw(master)
path()

t.exitonclick() 
