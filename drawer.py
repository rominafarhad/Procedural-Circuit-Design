import turtle
import os

def setup_pen():
    screen = turtle.Screen()
    screen.setup(900, 600)
    screen.title("Engineering Schematic Generator v1.0")
    
    t = turtle.Turtle()
    t.speed(0)
    t.pensize(2)
    t.color("#2c3e50")
    return t, screen

def draw_resistor(t):
    t.forward(15)
    for _ in range(3):
        t.right(60)
        t.forward(10)
        t.left(120)
        t.forward(10)
        t.right(60)
    t.forward(15)

def draw_capacitor(t):
    t.forward(20)
    t.left(90)
    t.forward(15)
    t.backward(30)
    t.forward(15)
    t.right(90)
    
    t.penup()
    t.forward(10)
    t.pendown()
    
    t.left(90)
    t.forward(15)
    t.backward(30)
    t.forward(15)
    t.right(90)
    t.forward(20)

def reset_position(t, x, y):
    t.penup()
    t.goto(x, y)
    t.setheading(0)
    t.pendown()

def save_output(turtle_screen, filename):
    # Ensure output directory exists
    if not os.path.exists('output'):
        os.makedirs('output')
    
    # Save as PostScript (Standard Vector format for Turtle)
    canvas = turtle_screen.getcanvas()
    canvas.postscript(file=f"output/{filename}.ps")
    print(f"Vector graphic saved to output/{filename}.ps")