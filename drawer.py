import turtle
import os

class CircuitDrawer:
    """
    A class to handle the visual rendering of electrical components 
    using the Turtle graphics library.
    """
    def __init__(self):
        self.t, self.screen = self.setup_pen()
        self.counters = {"R": 0, "C": 0, "I": 0, "S": 0}
        # Professional Industrial Color Palette
        self.colors = {
            "R": "#E74C3C", # Resistor: Red
            "C": "#3498DB", # Capacitor: Blue
            "I": "#27AE60", # Inductor: Green
            "S": "#F39C12", # Voltage Source: Orange
            "L": "#7F8C8D"  # Wire/Line: Grey
        }

    def setup_pen(self):
        """Initializes the drawing canvas and turtle settings."""
        screen = turtle.Screen()
        screen.setup(1200, 900)
        screen.bgcolor("#FDFEFE")
        screen.title("Pro-Grade Industrial Network Generator v4.5")
        t = turtle.Turtle()
        t.speed(0) # Maximum rendering speed
        t.pensize(2)
        return t, screen

    def _prepare(self, label_type):
        """Handles component indexing, coloring, and text labeling."""
        self.counters[label_type] += 1
        self.t.color(self.colors[label_type])
        curr = self.t.position()
        self.t.penup()
        # Offset label position for better readability
        self.t.sety(curr[1] + 18) 
        self.t.write(f"{label_type}{self.counters[label_type]}", align="center", font=("Arial", 8, "bold"))
        self.t.goto(curr)
        self.t.pendown()

    def draw_resistor(self):
        """Draws a standard IEEE resistor symbol."""
        self._prepare("R")
        self.t.forward(12)
        for _ in range(3):
            self.t.right(60); self.t.forward(8); self.t.left(120); self.t.forward(8); self.t.right(60)
        self.t.forward(12)
        self.t.color(self.colors["L"]) # Reset to wire color

    def draw_capacitor(self):
        """Draws a non-polarized capacitor symbol."""
        self._prepare("C")
        self.t.forward(15); self.t.left(90); self.t.forward(12); self.t.backward(24); self.t.forward(12); self.t.right(90)
        self.t.penup(); self.t.forward(8); self.t.pendown()
        self.t.left(90); self.t.forward(12); self.t.backward(24); self.t.forward(12); self.t.right(90)
        self.t.forward(15)
        self.t.color(self.colors["L"])

    def draw_inductor(self):
        """Draws a coil-based inductor symbol."""
        self._prepare("I")
        for _ in range(4):
            self.t.circle(4, 180); self.t.right(180)
        self.t.setheading(self.t.heading() + 180)
        self.t.color(self.colors["L"])

    def draw_source(self):
        """Draws a DC Voltage Source circle."""
        self._prepare("S")
        self.t.forward(12); self.t.penup(); self.t.goto(self.t.xcor(), self.t.ycor()-10); self.t.pendown()
        self.t.circle(10); self.t.penup(); self.t.goto(self.t.xcor(), self.t.ycor()+10); self.t.pendown()
        self.t.forward(12)
        self.t.color(self.colors["L"])

    def save_output(self, filename):
        """Exports the final drawing as a PostScript vector file."""
        if not os.path.exists('output'): os.makedirs('output')
        self.screen.getcanvas().postscript(file=f"output/{filename}.ps")