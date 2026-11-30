# Roman Torres, Period 1, Maze generator

import turtle as t
import random

# getting the rows and columns numbers

rows = 10
columns = 10

# Making the pen


pen = t.Turtle()
pen.shape("square")
pen.pensize("25")
pen.pencolor("black")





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
    return master
        
        
def draw(master):
    for i in range(rows):
        pen.penup()
        pen.goto(-500, 525 - (i * 25))
        pen.setheading(0)
        rows_list = i - 1  
        for i in master[rows_list]:
            if i == 0:
                pen.penup()
                pen.forward(25)
            elif i == 1:
                pen.pendown()
                pen.pencolor("black")
                pen.forward(25)

def path():
    pen.penup()
    pen.goto(-475,500)
    pen.color("white")
    pen.pendown()

    pen.setheading(270)
    pen.forward(50)

    pen.setheading(0)
    pen.forward(75)

    pen.setheading(270)
    pen.forward(50)

    pen.setheading(180)
    pen.forward(50)

    pen.setheading(270)
    pen.forward(100)

    pen.setheading(0)
    pen.forward(50)

    pen.setheading(90)
    pen.forward(50)

    pen.setheading(0)
    pen.forward(75)

    pen.setheading(90)
    pen.forward(50)

    pen.setheading(0)
    pen.forward(50)

    pen.setheading(270)
    pen.forward(200)

# building the master list

master = sectors()

# Calling the master list and drawing 

draw(master)
path()

t.exitonclick() 
