# Roman Torres, Period 1, Maze generator

import turtle as t
import random

# getting the rows and columns numbers
s=t.Screen()

p = t.Turtle()
p.hideturtle()
p.pencolor("black")
p.teleport(-100, 325)
p.write("You can reload this maze in the terminal.")


rows = 20
columns = 20

pen = t.Turtle()
pen.shape("square")
pen.hideturtle()
pen.pencolor("black")
pen.speed(0)


# Making the pen


def border_setup():
    border = t.Turtle()
    border.speed(0)
    border.pensize(50)
    border.teleport(-275, 275)
    border.forward(575)
    border.right(90)
    border.forward(575)
    border.right(90)
    border.forward(575)
    border.right(90)
    border.forward(575)



def sectors():
    master = [[],[],[],[],[],[],[],[],[],[],[],[],[],[],[],[],[],[],[],[]]
    for i in range(rows):

        rows_list = i - 2

        for i in range(columns+1):
            spot = random.randint(0,1)

            if master[rows_list-1] == 1:
                master[rows_list].append(0)
            else:
                master[rows_list].append(spot)


    return master



def square(p,c):
    p.fillcolor(c)
    p.begin_fill()
    for i in range(4):
        p.forward(25)
        p.left(90)
    p.end_fill()
    






def draw(master):
    for i in range(rows+1):
        pen.penup()
        pen.goto(-250, 225 - (i * 25))
        pen.setheading(0)
        rows_list = i - 1  
        for i in master[rows_list]:
            if i == 0:
                pen.pendown()
                square(pen, "white")
                pen.forward(25)
            elif i == 1:
                pen.pendown()
                square(pen, "black")
                pen.forward(25)

def path():
    pen.penup()
    pen.goto(-250,300)
    pen.color("black")
    pen.pendown()

    pen.setheading(270)
    for i in range(1,12):
        square(pen, "white")
        pen.forward(25)

    pen.setheading(0)
    for i in range(10):
        square(pen,"white")
        pen.forward(25)

    pen.setheading(90)
    for i in range(4):
        square(pen,"white")
        pen.forward(25)
    pen.backward(25)

    pen.setheading(0)
    for i in range(8):
        square(pen,"white")
        pen.forward(25)
    pen.backward(25)

    pen.setheading(270)
    for i in range(10):
        square(pen, "white")
        pen.forward(25)

    pen.setheading(0)
    for i in range(3):
        square(pen, "white")
        pen.forward(25)
    pen.left(90)
    pen.forward(25)

    pen.setheading(270)
    for i in range(8):
        square(pen,"white")
        pen.forward(25)

retry = False
while retry == False:
    
    border_setup()
    # building the master list
    t.tracer(0)
    master = sectors()

    # Calling the master list and drawing 

    draw(master)
    path()


    yep = ["yep", "yes", "y"]
    nope = ["nope", "no", "n"]

    while True:
        try:
            good = input("Is this maze adiquate (Y/N).").lower()
            if good not in yep and good not in nope:
                raise TypeError("that wasn't an option")
        except:
            print("That wasn't an option")
        else:
            break

    if good in yep:
        print("Great! Bye.")
        retry = True
    if good in nope:
        print("Okay, we'll rerun the program for you.")
    t.update()
t.exitonclick() 
