import turtle
import os

class CircuitDrawer:
    def __init__(self):
        self.t, self.screen = self.setup_pen()
        self.counters = {"R": 0, "C": 0, "I": 0, "S": 0}

    def setup_pen(self):
        screen = turtle.Screen()
        screen.setup(1200, 900)
        screen.title("Ultra-Advanced Network Topology Generator v3.0")
        t = turtle.Turtle()
        t.speed(0) # Fastest drawing
        t.pensize(2)
        t.color("#1a1a1a")
        return t, screen

    def _write_label(self, label_type):
        """Internal method to label components (e.g., R1, C1)"""
        self.counters[label_type] += 1
        current_pos = self.t.position()
        self.t.penup()
        # Offset label slightly above the component
        self.t.sety(current_pos[1] + 15)
        self.t.write(f"{label_type}{self.counters[label_type]}", align="center", font=("Arial", 8, "bold"))
        self.t.goto(current_pos)
        self.t.pendown()

    def draw_resistor(self):
        self._write_label("R")
        self.t.forward(10)
        for _ in range(3):
            self.t.right(60); self.t.forward(8); self.t.left(120); self.t.forward(8); self.t.right(60)
        self.t.forward(10)

    def draw_capacitor(self):
        self._write_label("C")
        self.t.forward(15)
        self.t.left(90); self.t.forward(12); self.t.backward(24); self.t.forward(12); self.t.right(90)
        self.t.penup(); self.t.forward(8); self.t.pendown()
        self.t.left(90); self.t.forward(12); self.t.backward(24); self.t.forward(12); self.t.right(90)
        self.t.forward(15)

    def draw_inductor(self):
        self._write_label("I")
        for _ in range(4):
            self.t.circle(4, 180)
            self.t.right(180)
        self.t.setheading(self.t.heading() + 180)

    def draw_source(self):
        self._write_label("S")
        self.t.forward(10)
        self.t.penup(); self.t.goto(self.t.xcor(), self.t.ycor()-10); self.t.pendown()
        self.t.circle(10)
        self.t.penup(); self.t.goto(self.t.xcor(), self.t.ycor()+10); self.t.pendown()
        self.t.forward(10)

    def save_output(self, filename):
        if not os.path.exists('output'):
            os.makedirs('output')
        canvas = self.screen.getcanvas()
        canvas.postscript(file=f"output/{filename}.ps")
        print(f"Exported to output/{filename}.ps")